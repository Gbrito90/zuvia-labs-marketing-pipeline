import sys
import asyncio
from pathlib import Path
from playwright.async_api import async_playwright

VIEW_W = 420
VIEW_H = 525
SCALE = 1080 / 420  # 2.5714...


async def export_slides(input_html: Path, output_dir: Path, slide_names: list[str]):
    output_dir.mkdir(parents=True, exist_ok=True)
    total = len(slide_names)
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page(
            viewport={"width": VIEW_W, "height": VIEW_H},
            device_scale_factor=SCALE,
        )
        html_content = input_html.read_text(encoding="utf-8")
        await page.set_content(html_content, wait_until="networkidle")
        await page.wait_for_timeout(1200)  # fontes ja embutidas em base64, wait curto basta

        await page.evaluate("""() => {
            document.querySelectorAll('.ig-header,.ig-dots,.ig-actions,.ig-caption')
                .forEach(el => el.style.display='none');
            const frame = document.querySelector('.ig-frame');
            frame.style.cssText = 'width:420px;height:525px;max-width:none;border-radius:0;box-shadow:none;overflow:hidden;margin:0;border:none;';
            const viewport = document.querySelector('.carousel-viewport');
            viewport.style.cssText = 'width:420px;height:525px;aspect-ratio:unset;overflow:hidden;cursor:default;';
            document.body.style.cssText = 'padding:0;margin:0;display:block;overflow:hidden;background:#000;';
        }""")
        await page.wait_for_timeout(200)

        for i, name in enumerate(slide_names):
            await page.evaluate(
                """(idx) => {
                    const track = document.querySelector('.carousel-track');
                    track.style.transition = 'none';
                    track.style.transform = 'translateX(' + (-idx * 420) + 'px)';
                }""",
                i,
            )
            await page.wait_for_timeout(250)
            out_path = output_dir / name
            await page.screenshot(
                path=str(out_path),
                clip={"x": 0, "y": 0, "width": VIEW_W, "height": VIEW_H},
            )
            print(f"Exported {i+1}/{total} -> {out_path}")

        await browser.close()


if __name__ == "__main__":
    html_path = Path(sys.argv[1])
    out_dir = Path(sys.argv[2])
    names = sys.argv[3:]
    asyncio.run(export_slides(html_path, out_dir, names))
