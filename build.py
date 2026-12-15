"""Rebuild the web pages from the README files.   python3 build.py   (needs pandoc)
Add homework: make homework/<date>-<name>/README.md, add a line to ITEMS and to README.md, run this."""
import html, os, re, subprocess
ITEMS = [  # folder, title, date, one line, picture (or None)
    ("2026-12-14-kotor-manaan", "KOTOR Manaan: Two Networks, One Router", "2026-12-14",
     "Packet Tracer lab: addressing, routing, ARP and a swapped-cable fault. Extra: the same lab in CML with packet captures.",
     "KOTOR-13-animation-ping-across-Manaan.gif"),
    ("2026-11-30-wan-basics-quiz", "WAN Basics and IP Routing: Chapter 3 Quiz", "2026-11-30",
     "My answers, my reasoning, and what I got wrong.", None),
    ("2025-12-29-ansible-three-interfaces", "Three Interfaces, One Router, Automated with Ansible", "2025-12-29",
     "Diagram, addressing plan and an Ansible playbook for BGP, OSPF, EIGRP and IPsec.", "diagram.jpg"),
]
HEAD = ('<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1">'
        '<title>%s</title><link rel="stylesheet" href="%sstyle.css"></head><body>\n')
os.chdir(os.path.dirname(os.path.abspath(__file__)))
cards = ""
for folder, title, date, line, pic in ITEMS:
    d = "homework/" + folder
    body = subprocess.run(["pandoc", "-f", "gfm", "-t", "html", "--syntax-highlighting=none", d + "/README.md"],
                          capture_output=True, text=True, check=True).stdout
    for f in re.findall(r'(?:src|href)="([^"#]+)"', body):
        assert f.startswith("http") or os.path.exists(d + "/" + f), (folder, f)
    body = body.replace("<img ", '<img loading="lazy" ')
    with open(d + "/index.html", "w") as o:
        o.write(HEAD % (html.escape(title), "../../")
                + '<nav><a href="../../index.html">← All homework</a></nav>\n' + body + "</body></html>\n")
    img = '<img src="%s/%s" alt="">' % (d, pic) if pic else ""
    cards += '<a class="card" href="%s/index.html"><h2>%s</h2><small>%s</small><p>%s</p>%s</a>\n' % (
        d, html.escape(title), date, html.escape(line), img)
with open("index.html", "w") as o:
    o.write(HEAD % ("Cisco class homework", "") + "<h1>Cisco class homework</h1>\n<p>Nikolas · newest first</p>\n"
            + cards + "</body></html>\n")
print(len(ITEMS), "pages")
