import subprocess, pathlib, re

SRC = {
 "v1": dict(md="/home/user/IELTS/volume-1-textbook/Ch01-Introduction-to-IELTS-Academic.md",
            voln="Volume One", volt="Student Textbook"),
 "v3": dict(md="/home/user/IELTS/volume-3-teacher/Ch01-Teacher-Manual.md",
            voln="Volume Three", volt="Teacher's Manual and Answer Key"),
}
COVER = """<!DOCTYPE html><html><head><meta charset='utf-8'><style>{css}</style></head><body>
<div class="cover">
  <div class="eyebrow">Original preparation programme</div>
  <h1>IELTS Academic<b>Strategy, Practice<br>and Exam Simulation</b></h1>
  <div class="goldrule"></div>
  <div class="sub">Chapter 1 — Introduction to IELTS Academic</div>
  <div class="vol">
    <div class="rule"></div>
    <div class="n">{voln}</div>
    <div class="t">{volt}</div>
    <div class="rule"></div>
    <div class="meta">Developed from the methodology of <i>IELTS Target Band 7 — Academic Module</i>
    by Simone Braverman, and updated to current official IELTS requirements.<br>
    All practice material is original and is not official IELTS content.</div>
  </div>
</div></body></html>"""

bookcss = pathlib.Path("book.css").read_text()
covcss  = pathlib.Path("cover.css").read_text()
for key, s in SRC.items():
    md = pathlib.Path(s["md"]).read_text()
    md = re.sub(r'^# IELTS ACADEMIC.*?\n## Volume [^\n]*\n', '', md, count=1, flags=re.S)
    body = subprocess.run(["pandoc","-f","gfm+task_lists","-t","html5","--wrap=none"],
                          input=md, capture_output=True, text=True, check=True).stdout
    pathlib.Path(f"{key}-cover.html").write_text(COVER.format(css=covcss, **s))
    pathlib.Path(f"{key}-body.html").write_text(
        "<!DOCTYPE html><html><head><meta charset='utf-8'>"
        f"<style>{bookcss}</style></head><body>{body}</body></html>")
    print("ok", key)
