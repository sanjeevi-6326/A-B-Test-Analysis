import csv, math
from PIL import Image, ImageDraw, ImageFont
rows = list(csv.DictReader(open("ab_test.csv")))
s = {}
for g in "AB":
    x = [int(r["converted"]) for r in rows if r["group"] == g]
    s[g] = (len(x), sum(x), sum(x)/len(x))
(na, ca, pa), (nb, cb, pb) = s["A"], s["B"]
pool = (ca+cb)/(na+nb)
z = (pb-pa) / math.sqrt(pool*(1-pool)*(1/na+1/nb))
p = math.erfc(abs(z)/math.sqrt(2))
se = math.sqrt(pa*(1-pa)/na + pb*(1-pb)/nb)
lo, hi = pb-pa-1.96*se, pb-pa+1.96*se
out = (f"A: {ca}/{na} = {pa:.2%}\nB: {cb}/{nb} = {pb:.2%}\nDifference: {(pb-pa)*100:.2f} points\n"
       f"Relative lift: {(pb-pa)/pa:.1%}\nz = {z:.2f}, p-value = {p:.4f}\n95% CI: {lo*100:.2f} to {hi*100:.2f} points\n")
print(out); open("results.txt", "w").write(out)
def F(n, b=False): return ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/DejaVuSans{'-Bold' if b else ''}.ttf", n)
im = Image.new("RGB", (1200, 1200), "#0f172a"); d = ImageDraw.Draw(im)
d.text((70, 60), "A/B Test: Checkout Button", font=F(58, True), fill="white")
d.text((70, 145), "Conversion rate • simulated data", font=F(30), fill="#94a3b8")
top = max(pa, pb)
for i, (n, v, c) in enumerate([("A (old)", pa, "#64748b"), ("B (new)", pb, "#38bdf8")]):
    x = 210+i*460; h = 650*v/top
    d.rectangle((x, 950-h, x+320, 950), fill=c)
    d.text((x+160, 915-h), f"{v:.2%}", font=F(48, True), fill="white", anchor="mm")
    d.text((x+160, 990), n, font=F(36), fill="white", anchor="mm")
d.text((600, 1090), f"p-value = {p:.4f} • 95% CI: {lo*100:.2f} to {hi*100:.2f} points", font=F(30), fill="#38bdf8", anchor="mm")
im.save("ab_chart.png")
