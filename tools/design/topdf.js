const { chromium } = require('playwright');
const jobs = [
  { k:'v1', run:'Volume 1 · Student Textbook — Chapter 1',
    out:'/home/user/IELTS/build/Volume-1-Student-Textbook-Chapter-1.pdf' },
  { k:'v3', run:"Volume 3 · Teacher's Manual — Chapter 1",
    out:'/home/user/IELTS/build/Volume-3-Teachers-Manual-Chapter-1.pdf' },
];
(async () => {
  const b = await chromium.launch();
  for (const j of jobs) {
    const pg = await b.newPage();
    await pg.goto('file://' + process.cwd() + '/' + j.k + '-cover.html', { waitUntil:'load' });
    await pg.pdf({ path: j.k + '-cover.pdf', width:'210mm', height:'297mm', printBackground:true,
                   margin:{top:'0',bottom:'0',left:'0',right:'0'} });
    await pg.goto('file://' + process.cwd() + '/' + j.k + '-body.html', { waitUntil:'load' });
    await pg.pdf({ path: j.k + '-body.pdf', format:'A4', printBackground:true,
      displayHeaderFooter:true,
      margin:{ top:'20mm', bottom:'18mm', left:'18mm', right:'18mm' },
      headerTemplate:`<div style="width:100%;font-family:Helvetica,Arial,sans-serif;font-size:7pt;
        color:#99A2AF;padding:0 18mm;letter-spacing:.07em;">${j.run}</div>`,
      footerTemplate:`<div style="width:100%;font-family:Helvetica,Arial,sans-serif;font-size:7.5pt;
        color:#16263F;padding:0 18mm;display:flex;justify-content:space-between;align-items:center;">
        <span style="color:#B08D3F;letter-spacing:.14em;font-size:6.5pt;">ORIGINAL PRACTICE MATERIAL — NOT OFFICIAL IELTS CONTENT</span>
        <span class="pageNumber"></span></div>`,
    });
    await pg.close();
    console.log('rendered', j.k);
  }
  await b.close();
})();
