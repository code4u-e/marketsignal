# MarketSignal

Turn enquiries and sales into clear decisions. A small, private, offline-friendly tool for home sellers.

## Run it

```
python run.py
```

This opens `http://localhost:8000/index.html`. Only this computer can open it.

To use it on a phone, host the folder on any static host with HTTPS (GitHub Pages, Netlify, Cloudflare Pages). Then open it on the phone and choose **Install app** or **Add to Home Screen**. After the first visit it works without internet.

## How it decides

- **Conversion** = sales ÷ enquiries. If someone asks and then buys, tap both.
- **Too early**: fewer than 8 enquiries in a category.
- **Make more / Keep steady / Hold for now**: compares the category with the shop average. It only counts as clearly above or below when the gap is bigger than normal chance variation (one standard error), so one or two sales can't flip the advice.
- **Trend**: a Google Trends check the seller picks wins. Otherwise the app compares the seller's own enquiries in the last 14 days with the 14 days before.
- **Small test batch**: interest is rising on a new or weak item, or falling on a strong one.
- **Price ranges** come from the seller's own prices, split into thirds.

## CSV format

```
product,category,price,type,date
Printed Kurti,Kurti,2200,enquiry,2026-11-30 14:05
Printed Kurti,Kurti,2200,sale,2026-11-30 15:10
Silk Shawl,Dupatta,4800,product,
```

- `type`: `enquiry`, `sale`, or `product` (a product with no taps yet).
- `date` is optional (`YYYY-MM-DD`, time optional).
- **Download my data** writes this exact format, so a backup can be uploaded again.

## Files

| File | What it is |
|---|---|
| `index.html` | Homepage |
| `app.html` | The app (all logic is inside) |
| `fonts.css`, `fonts/` | Bundled fonts (SIL Open Font License, see `fonts/OFL.txt`) |
| `manifest.webmanifest`, `icons/`, `sw.js` | Install and offline support |
| `run.py` | Local server |

All data stays in the browser's local storage on the device.
