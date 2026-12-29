from pathlib import Path
from playwright.sync_api import sync_playwright
import os

with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.getenv('CHROMIUM'))
    page = browser.new_page()
    requests, errors = [], []
    page.on('request', lambda r: requests.append(r.url))
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.goto(Path('index.html').resolve().as_uri())
    def click(name):
        page.locator('#'+name).click(timeout=2000)
    def enter(text):
        page.fill('#source', text)
    def result():
        return page.input_value('#result')
    click('sample')
    sample = page.input_value('#source')
    masked = result()
    assert 'Maya' not in masked and '@' not in masked and '555' not in masked
    assert masked.count('_EMAIL_1]') == 2
    click('restore')
    enter(masked)
    assert result() == sample
    click('mask')
    enter('other@example.org')
    click('restore')
    assert result() == masked
    click('clear')
    enter('123-45-6789 and 4111 1111 1111 1111')
    assert '_SSN_' in result() and '_CARD_' in result()
    enter('a@example.org')
    page.fill('#phrase','a@example.org')
    click('add')
    assert '@' not in result()
    click('clear')
    assert result() == '' and page.locator('#copy').is_disabled()
    enter('<b>hello</b>')
    assert result() == '<b>hello</b>' and not page.locator('b').count()
    enter('x'*20001)
    assert not result() and page.locator('#copy').is_disabled()
    for width in [360, 1280]:
        page.set_viewport_size(dict(width=width,height=800))
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    assert len(requests)==1 and not errors, (requests,errors)
    browser.close()
    print('Offline browser checks passed')
