import argparse, concurrent.futures, json, re, time
from pathlib import Path
from urllib.parse import urlparse, parse_qs
import xml.etree.ElementTree as ET
import requests
from bs4 import BeautifulSoup

BASE = 'https://us.primalstrength.com'
NS = {'s': 'http://www.sitemaps.org/schemas/sitemap/0.9'}
ROOT = Path(__file__).parent
parser = argparse.ArgumentParser(description='GET-only public page inquiry form and popup regression check. Never submits forms.')
parser.add_argument('--theme', default='142304510051')
parser.add_argument('--output', default='evidence/rendered-inventory-live.json')
args = parser.parse_args()

def get(url):
    response = requests.get(url, timeout=35)
    response.raise_for_status()
    return response.text

sitemap_urls = [n.text for n in ET.fromstring(get(BASE + '/sitemap.xml')).findall('.//s:loc', NS)]
urls = [BASE + '/']
for sitemap in sitemap_urls:
    if 'sitemap_pages_' in sitemap or 'sitemap_blogs_' in sitemap:
        urls += [n.text for n in ET.fromstring(get(sitemap)).findall('.//s:url/s:loc', NS)]
urls = list(dict.fromkeys(urls))

def inspect(url):
    try:
        text = get(url + ('&' if '?' in url else '?') + 'preview_theme_id=' + args.theme)
        soup = BeautifulSoup(text, 'html.parser')
        forms = []
        issues = []
        for form in soup.find_all('form'):
            action = form.get('action', '')
            if any(x in action for x in ['/search', '/cart', '/localization', '/account', '/customer_authentication']):
                continue
            if form.select_one('[name="contact[tags]"][value*="newsletter"]'):
                continue
            if not ('formspree.io' in action or form.select_one('input[type=email],textarea') or form.get('id', '').lower().endswith('form')):
                continue
            fields = [{'name': e.get('name'), 'required': e.has_attr('required'), 'type': e.get('type', e.name)} for e in form.select('input[name],select[name],textarea[name]')]
            segment = form.select_one('[name="market_segment"]')
            entry = {'id': form.get('id'), 'action': action, 'fields': fields, 'novalidate': form.has_attr('novalidate'), 'market_required': bool(segment and segment.has_attr('required'))}
            forms.append(entry)
            if 'formspree.io' in action and not entry['market_required']:
                issues.append('Missing required market_segment: ' + str(form.get('id')))
            if 'formspree.io' not in action and form.find('textarea'):
                issues.append('Non-Formspree inquiry: ' + str(form.get('id')) + ' -> ' + action)
        triggers = []
        for button in soup.select('.open-popup[data-id]'):
            target = button.get('data-id', '')
            elements = soup.find_all(id=target) if target else []
            modal = elements[0] if elements else None
            entry = {'label': button.get_text(' ', strip=True), 'target': target, 'matches': len(elements), 'forms': len(modal.find_all('form')) if modal else 0}
            triggers.append(entry)
            if len(elements) != 1:
                issues.append('Unresolved or duplicated popup target: ' + target)
            elif not modal.find('form') and not modal.find('iframe'):
                issues.append('Empty inquiry popup: ' + target)
        legacy = bool(re.search(r'hbspt\.forms\.create\s*\(', text))
        return {'url': url, 'forms': forms, 'triggers': triggers, 'legacy_hubspot_script': legacy, 'issues': issues}
    except Exception as error:
        return {'url': url, 'error': str(error), 'issues': ['Fetch failed']}

print(f'Checking {len(urls)} public page/blog URLs, GET only, theme {args.theme}', flush=True)
results = []
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
    for i, result in enumerate(pool.map(inspect, urls), 1):
        results.append(result)
        if i % 20 == 0:
            print(f'Checked {i}/{len(urls)}', flush=True)
output = {'theme': args.theme, 'urls_checked': len(results), 'results': results}
(ROOT / args.output).write_text(json.dumps(output, indent=2) + '\n')
for result in results:
    if result.get('forms') or result.get('triggers') or result.get('legacy_hubspot_script') or result['issues']:
        print(json.dumps({k:v for k,v in result.items() if k != 'forms'}), flush=True)
        for form in result.get('forms', []):
            print(' FORM', form['id'], form['action'], 'market_required', form['market_required'], 'novalidate', form['novalidate'], flush=True)
print('FINISHED', len(results), 'pages;', sum(len(r['issues']) for r in results), 'issues', flush=True)
