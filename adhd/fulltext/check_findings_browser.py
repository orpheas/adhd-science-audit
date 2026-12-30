"""Run directly with Playwright and Chromium after building explorer.html."""
from pathlib import Path
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path='/usr/bin/chromium', args=['--no-sandbox'])
    page = browser.new_page(viewport={'width': 375, 'height': 750})
    page.set_default_timeout(5000)
    errors = []
    page.on('pageerror', lambda error: errors.append(str(error)))
    page.set_content(Path(__file__).with_name('explorer.html').read_text())
    assert page.input_value('#mode')=='top100'
    assert 'of 51 records' in page.inner_text('#count')
    assert page.evaluate("cited.filter(p=>p.pending).every(p=>!p.insight&&!p.deepReview&&!p.citationCheck&&!p.historical_tests&&p.finding[0]==='none')")
    page.evaluate("location.hash='issues'")
    page.wait_for_selector('#focus .risk[aria-pressed=true]')
    for view, query, level, phrase in [
        ('reviews','39919144','risk','retraction'),
        ('reviews','41406085','none','notice'),
        ('reviews','36977764','context','crosses zero'),
        ('cited','17541055','context','5.29% estimate'),
        ('cited','10591283','verify','1.85'),
        ('cited','27189265','context','5.3%'),
        ('cited','9000892','context','Barkley proposed'),
        ('cited','16919409','context','11 scanner peaks'),
        ('cited','24464188','verify','Two entries'),
        ('cited','19738093','risk','PET plots'),
        ('cited','19252145','verify','age-by-sex interaction'),
        ('cited','30097390','context','Direct trials'),
        ('cited','17888409','verify','coding check'),
        ('cited','19625983','match','rounding'),
        ('cited','12003449','none','Full text pending'),
        ('history','22912605','risk','The classifier m'),
        ('history','22969710','verify','One row cannot f'),
        ('history','24260229','risk','The 90.18% peak '),
        ('history','23060754','verify','Personal charact'),
        ('history','22973200','context','The winning scor'),
        ('history','23267318','context','Site results imp'),
        ('history','22888314','match','All six rows fit'),
        ('history','20410712','verify','Frontal gray mat'),
        ('history','19730275','verify','Two thinning res'),
        ('history','22065528','context','Usable scans cov'),
        ('history','23566821','context','Diffusion scans '),
        ('history','22418014','verify','All ten baseline'),
        ('history','23726514','context','Men made up 67% '),
        ('history','18841089','risk','Neither highligh'),
        ('history','23582873','context','One of three sib'),
        ('history','25956761','context','Two pooled assoc'),
        ('history','21334568','context','The motion test '),
        ('history','20728873','context','No Figure 2 conn'),
        ('history','23382713','verify','One classifier r'),
        ('history','24565362','verify','Subgroup counts '),
        ('history','22153589','risk','Figure 5 lists 187'),
        ('history','26109476','verify','Head motion give'),
        ('history','23696790','risk','Only one of thre'),
        ('history','24586543','verify','The right ventra'),
        ('history','22262882','context','The dopamine ass'),
        ('history','20856250','verify','A motivation cor'),
        ('history','23928090','match','Both reward meta'),
        ('history','21784302','context','Direct medicatio'),
        ('history','21073458','match','The medication, '),
        ('history','19755575','context','Symptoms improve'),
        ('history','21664605','verify','Positive correla'),
        ('history','19281801','verify','Identical reacti'),
        ('history','19917597','verify','The overall amyg'),
        ('history','18724253','context','The prefrontal f'),
        ('history','31752659','risk','Local overlap disappeared'),
        ('history','25338631','verify','The education test'),
        ('history','22613230','verify','The reported 54%'),
        ('current', 'PMC10078617', 'verify', 'The review counted'),
        ('current', 'PMC8623097', 'context', 'The number of usab'),
        ('current', 'PMC7201297', 'verify', 'The direct medicat'),
        ('current', 'PMC7064804', 'context', 'One of five sympto'),
        ('current', 'PMC7005005', 'context', 'Adjacent connectiv'),
        ('current', 'PMC8766417', 'risk', 'Both genotype grou'),
        ('current', 'PMC10017865', 'verify', 'The supplementary '),
        ('current', 'PMC7568198', 'context', 'The reported tests'),
        ('current', 'PMC11443291', 'verify', 'The Results assign'),
        ('current', 'PMC8721295', 'context', 'Three retinal sect'),
        ('current', 'PMC11651133', 'context', 'The authors correc'),
        ('current', 'PMC7138849', 'verify', 'Two genetic compar'),
        ('current', 'PMC9046584', 'match', 'All four SPECT cor'),
        ('current', 'PMC10520784', 'risk', 'Test diagnoses may'),
        ('current', 'PMC8477011', 'verify', 'The supplement rep'),
        ('current', 'PMC8167232', 'context', 'Adding MRI, tasks '),
        ('current', 'PMC7160297', 'verify', 'Two test statistic'),
        ('current', 'PMC9600696', 'context', 'EEG accuracy fell '),
        ('current', 'PMC10968027', 'risk', 'The 99.1% accuracy'),
        ('current', 'PMC10877365', 'context', 'The 11-channel EEG'),
        ('history','26157971','verify','Two reported behavioral effects'),
        ('history','26157979','verify','The parietal signals'),
        ('history','24179746','context','Methylphenidate changed'),
        ('history','25379431','verify','Five comparisons'),
        ('history','23696841','verify','ADHD sensitivity was'),
        ('history','23162440','risk','missed 40 of 78'),
        ('history','29664902','risk','missed 42 of 77'),
        ('history','28943846','match','All 19 classification'),
        ('current','PMC11688437','verify','The 81% test'),
        ('current','PMC9214968','verify','wearable advantage'),
        ('current','PMC9599506','risk','Six inputs closely match'),
        ('history','26307356','verify','Three atlases place'),
        ('history','18590567','context','Four primary pap'),
        ('history','24314347','context','The 212 entries '),
        ('history','22983386','context','Fifty-five imaging studies'),
        ('history','26846227','context','Four of five rep'),
        ('history','30790635','verify','One table lists '),
        ('history','26321911','verify','paired t'),
        ('current','PMC11486369','risk','180 matrices'),
        ('current','PMC9902465','verify','out of 100'),
        ('current','PMC7071874','verify','controls'),
        ('current','PMC9433545','context','74.2%'),
        ('current','PMC11489689','risk','97.23%'),
        ('current','PMC7517519','verify','797 participants'),
        ('current','PMC7851168','context','0.56 AUC'),
        ('current','PMC8653781','risk','100% SPECT'),
        ('current','PMC7769943','risk','opposite'),
        ('current','PMC7093768','risk','withdrawal'),
        ('trials','','risk','interval')
    ]:
        page.click('[data-view='+view+']')
        page.fill('#query', query)
        page.click('#focus .'+level)
        summary = page.locator('main summary').first
        assert phrase in summary.inner_text(), (query,summary.inner_text())
        summary.click()
        page.wait_for_selector('details[open] .impact.'+level)
        assert page.evaluate('document.body.scrollWidth') == 375
    page.evaluate("location.hash='top100'")
    page.wait_for_function("document.querySelector('#mode').value==='top100'")
    assert '51' in page.inner_text('#stats') and '49' in page.inner_text('#stats')
    for batch,size in enumerate([25,25,1]):
        assert page.locator('main summary').count()==size
        assert page.locator('main .citation-check').count()==size
        assert 'pending' not in page.locator('main').inner_text().lower()
        assert page.evaluate('document.body.scrollWidth') == 375
        if batch<2: page.click('#next')
    page.select_option('#mode','pending')
    assert 'of 49 records' in page.inner_text('#count')
    for batch,size in enumerate([25,24]):
        assert page.locator('main .impact.none').count()==size
        assert not page.locator('main .citation-check').count()
        if not batch: page.click('#next')
    page.evaluate("location.hash='deep'")
    page.wait_for_function("document.querySelector('#mode').value==='deep'")
    assert page.locator('main summary').count()==10
    assert page.locator('main a[href*="TOP_CITED.md#rank-"]').count()==10
    assert '45.13' in page.locator('main details').last.text_content()
    page.evaluate("location.hash='ranks126'")
    page.wait_for_function("document.querySelector('#mode').value==='ranks126'")
    assert page.locator('main summary').count() == 25
    page.click('#focus .risk')
    assert page.locator('main summary').count() == 3
    page.fill('#query','25998281')
    page.locator('main summary').click()
    assert '3 of 61' in page.inner_text('main .impact')
    assert '3 of 31' in page.inner_text('main .impact')
    page.evaluate("location.hash='ranks151'")
    page.wait_for_function("document.querySelector('#mode').value==='ranks151'")
    assert page.locator('main summary').count() == 25
    page.click('#focus .risk')
    assert page.locator('main summary').count() == 5
    page.fill('#query','18219621')
    page.locator('main summary').click()
    assert '0.143' in page.inner_text('main .impact')
    assert page.locator('main a[href*="IMAGING_RECHECK.md"]').count()==1
    assert page.locator('main a[href*="PMC6870909"]').count() >= 1
    page.fill('#query','17185283')
    page.locator('main summary').click()
    assert '480,000' in page.inner_text('main .impact')
    page.fill('#query','')
    page.click('#focus .verify')
    assert '27276220' in page.inner_text('main summary')
    page.evaluate("location.hash='ranks176'")
    page.wait_for_function("document.querySelector('#mode').value==='ranks176'")
    assert page.locator('main summary').count() == 25
    page.click('#focus .none')
    assert page.locator('main summary').count() == 2
    page.click('#focus .risk')
    assert page.locator('main summary').count() == 3
    page.fill('#query','25721181')
    page.locator('main summary').click()
    assert '−0.23 to 0.55' in page.inner_text('main .impact')
    assert page.locator('main .impact a[href*="PMC4718926"]').count() == 1
    page.click("[data-view=images]")
    page.wait_for_selector("#images .mark")
    assert "Removing either Yang or Tamboer" in page.inner_text("#images")
    assert page.locator('#images a[href*="CAUDATE.md"]').count()==1
    assert page.locator('#images a[href*="CAUDATE_EXTENT.md"]').count()==1
    assert page.locator('#images a[href*="CAUDATE_FOCUS.md"]').count()==1
    for report in ("CHANNEL_REGISTRY", "FRONTAL", "ATOMOXETINE", "ODDBALL", "CROSSOVER", "MEDICATION_REVIEW", "FNIRS_THRESHOLDS", "TASK_IMAGING", "OPTICAL_CHECKS", "MOLECULAR_IMAGING", "MRI_VALIDATION", "EEG_VALIDATION", "DIAGNOSTIC_CHECKS", "SDM_INPUTS", "SPACE_CHECK", "CROSS_INPUTS", "ROMAN_ATLAS", "PEAK_OMISSIONS", "ROMAN_FIGURE", "ROMAN_REVIEWS"):
        assert page.locator(f'#images a[href*="{report}.md"]').count()==1
    assert "51 coordinate blocks" in page.inner_text("#images")
    assert page.locator('#images a[href*="IMAGING_INPUTS.md"]').count()==1
    assert "569 figures from 162 papers" in page.inner_text("#images")
    assert "245 visually screened" in page.inner_text("#images")
    assert page.locator('#images a[href*="FOLLOWUP_FIGURES.md"]').count()==1
    assert "66.5%" in page.inner_text("#images")
    assert page.locator("#images meter").count()==5
    assert "54.1%" in page.inner_text("#images")
    assert "107 correct" in page.inner_text("#images")
    assert "520 first volumes" in page.inner_text("#images")
    assert "68 of 172" in page.inner_text("#images")
    assert "40 regional tests" in page.inner_text("#images")
    for item in page.locator("#images details summary").all():
        if not item.locator("..").evaluate("e=>e.open"):
            item.click()
    page.wait_for_function("Array.from(document.querySelectorAll('#images img')).filter(i=>i.naturalWidth).length===12")
    for width in (375,1280):
        page.set_viewport_size({"width":width,"height":750})
        assert page.evaluate("document.body.scrollWidth") <= width
        assert page.locator("#images .mark:visible").count() == 12
    page.check("#hideboxes")
    assert not page.locator("#images .mark:visible").count()
    page.click("[data-view=reviews]")
    assert page.locator("#records").is_visible()
    page.click('[data-view=inflammation]')
    assert page.locator('main details').count() == 22
    assert page.evaluate('document.body.scrollWidth <= innerWidth')
    for term, evidence in [('Meijer','DGAT1'),('33936305','1.48'),('10.1038/s41398-021-01550-0','257 participants')]:
        page.fill('#query',term)
        page.locator('main summary').click()
        assert evidence in page.inner_text('main article')
        assert page.locator('main article a').count() == 2
    page.fill('#query','')
    page.click('#focus .risk')
    assert page.locator('main details').count() == 3
    page.click('[data-view=cited]')
    assert page.is_visible('#mode')
    assert not errors, errors
    browser.close()
