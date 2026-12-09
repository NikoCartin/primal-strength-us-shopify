import argparse, asyncio, json
from pathlib import Path
from playwright.async_api import async_playwright

ROOT = Path(__file__).parent
(ROOT / 'evidence').mkdir(exist_ok=True)
parser = argparse.ArgumentParser()
parser.add_argument('--theme', default='190343086179')
parser.add_argument('--output', default='evidence/browser-tests-dev.json')
parser.add_argument('--path', action='append')
parser.add_argument('--width', type=int)
args = parser.parse_args()
PATHS = ['/', '/pages/gym-planning', '/pages/leasing', '/pages/contact', '/pages/aftercare-services', '/pages/faq', '/pages/built-to-last-new', '/pages/ask-our-experts', '/pages/why-primal', '/pages/fibo-lead-form', '/pages/fibo-trade-form', '/blogs/featured-gyms/ross-edgleys-home-gym', '/blogs/featured-gyms/stoltman-strength-centre-invergordon', '/products/echelon-connect-ex-5s-22']

async def main():
    results = []
    async with async_playwright() as runtime:
        browser = await runtime.chromium.launch(executable_path='/usr/bin/chromium', headless=True, args=['--no-sandbox'])
        for width, height in [(w,h) for w,h in [(1280,900),(390,844)] if not args.width or args.width==w]:
            context = await browser.new_context(viewport={'width': width, 'height': height}, is_mobile=width < 750, has_touch=width < 750)
            mode = {'response': 'success'}
            requests = []
            dialogs = []
            async def intercept(route):
                request = route.request
                requests.append({'url': request.url, 'method': request.method, 'body': request.post_data or ''})
                if mode['response'] == 'network':
                    await route.abort('failed')
                else:
                    status = 200 if mode['response'] == 'success' else 422
                    await route.fulfill(status=status, content_type='application/json', body=json.dumps({'ok': status == 200, 'errors': [] if status == 200 else [{'message': 'Mocked validation error'}]}))
            await context.route('https://formspree.io/**', intercept)
            page = await context.new_page()
            async def dialog_handler(dialog):
                dialogs.append(dialog.message)
                await dialog.dismiss()
            page.on('dialog', dialog_handler)
            for path in [x for x in PATHS if not args.path or x in args.path]:
                print('Testing', width, path, flush=True)
                try:
                    response = await page.goto('https://us.primalstrength.com' + path + '?preview_theme_id=' + args.theme, wait_until='domcontentloaded', timeout=50000)
                    await page.wait_for_timeout(600)
                    theme = await page.evaluate('window.Shopify?.theme?.id')
                    assert str(theme) == args.theme, ('Wrong theme', theme)
                    checks = await page.evaluate('''() => {
                      const triggers = Array.from(document.querySelectorAll('.open-popup[data-id]')).map(b => {
                        b.click(); const p=document.getElementById(b.dataset.id);
                        const opened=!!p?.classList.contains('active');
                        const r={label:b.textContent.trim(),target:b.dataset.id,opened,forms:p?.querySelectorAll('form').length||0};
                        p?.querySelector('.form__close-btn')?.click();return r;
                      });
                      const forms=Array.from(document.querySelectorAll('form[action*="formspree.io"],form[data-primal-inquiry]')).map(f=>({id:f.id,action:f.action,marketRequired:!!f.querySelector('[name="market_segment"][required]'),required:Array.from(f.querySelectorAll('[required]')).map(e=>e.name)}));
                      return {triggers,forms};
                    }''')
                    assert all(t['opened'] and t['forms'] for t in checks['triggers']), checks['triggers']
                    assert all(f['marketRequired'] for f in checks['forms']), checks['forms']
                    ajax_ids = [f['id'] for f in checks['forms'] if f['id'] in ['GymDesignForm','LeasingInquiryForm','ContactSalesForm','ContactSupportForm','pdp-custom-quote-form'] or f['id'].startswith('pdp-bulk-quote-') or f['id'].startswith('pdp-request-quote-') or f['id'].startswith('PrimalInquiry--') or f['id'].startswith('sales-form--') or f['id'].startswith('gym-design-form--')]
                    tests = []
                    for form_id in ajax_ids:
                        before=len(requests)
                        preparation=await page.evaluate('''id=>{
                          window.lintrk=()=>{};window.gtag=()=>{};window.fbq=()=>{};
                          const f=document.getElementById(id),p=f.closest('.popup-form,.custom-form__wrapper,.contact-form__wrapper');
                          if(p)p.classList.add('active');
                          f.requestSubmit();
                          for(const e of f.querySelectorAll('[required]')){
                            if(e.tagName==='SELECT') e.value=Array.from(e.options).find(o=>o.value&&!o.disabled)?.value||'';
                            else e.value=e.type==='email'?'qa@example.invalid':e.type==='tel'?'+1 (555) 555-0123':e.type==='number'?'2':'QA example';
                          }
                          const market=f.querySelector('[name="market_segment"]'); const val=market.value;market.value='';f.requestSubmit();market.value=val;
                          const email=f.querySelector('input[type="email"]'); const old=email.value;email.value='invalid-email';f.requestSubmit();email.value=old;
                          return {valid:f.checkValidity(),phone:f.querySelector('input[type="tel"]')?.value};
                        }''',form_id)
                        await page.wait_for_timeout(50)
                        assert len(requests)==before, ('Invalid submission escaped',form_id)
                        assert preparation['valid'], ('Valid formatted input rejected',form_id)
                        for state in ['http','network','success']:
                            mode['response']=state
                            count=len(requests)
                            await page.evaluate('id=>document.getElementById(id).requestSubmit()',form_id)
                            await page.wait_for_timeout(250)
                            assert len(requests)==count+1, ('Expected one mocked request',form_id,state,len(requests)-count)
                            assert 'market_segment' in requests[-1]['body'], ('Missing segment payload',form_id)
                            if state!='success':
                                assert await page.evaluate('id=>!document.getElementById(id).querySelector("[type=submit]").disabled',form_id), ('Cannot retry',form_id,state)
                        success_visible=await page.evaluate('''id=>{
                          const f=document.getElementById(id),parent=f.parentElement;
                          const specific=document.getElementById(id.replace(/^sales-form--/,'sales-form-status--').replace(/^gym-design-form--/,'gym-design-form-status--'));
                          const candidates=[...parent.querySelectorAll('[role="status"], .success, .form-success'),specific].filter(Boolean);
                          return candidates.some(e=>/thank/i.test(e.textContent) && e.getBoundingClientRect().height>0 && getComputedStyle(e).display!=='none' && !e.hidden);
                        }''',form_id)
                        assert success_visible, ('Success confirmation hidden',form_id)
                        tests.append({'form':form_id,'emptyBlocked':True,'missingSegmentBlocked':True,'invalidEmailBlocked':True,'formattedPhoneAccepted':True,'httpRetry':True,'networkRetry':True,'mockedSuccess':True})
                    if path=='/pages/gym-planning':
                        await page.screenshot(path=str(ROOT/'evidence'/f'form-{args.theme}-{width}.png'),full_page=False)
                    results.append({'path':path,'width':width,'theme':theme,'checks':checks,'submissionTests':tests,'passed':True})
                except Exception as error:
                    results.append({'path':path,'width':width,'passed':False,'error':str(error)})
                    print('FAILED',str(error)[:300],flush=True)
            await context.close()
        await browser.close()
    (ROOT/args.output).write_text(json.dumps({'theme':args.theme,'realSubmissions':0,'results':results},indent=2)+'\n')
    failures=[r for r in results if not r['passed']]
    print('DONE',len(results),'page/viewport checks;',len(failures),'failures',flush=True)
    for failure in failures:print(failure,flush=True)
    if failures:raise SystemExit(1)

asyncio.run(main())
