import re
from datetime import datetime

from config.settings import BASE_DIR

SCREENSHOT_DIR = BASE_DIR / "reports" / "screenshots"


def take_screenshot(driver, name):
    """Simpan screenshot ke reports/screenshots/ dan kembalikan path-nya."""
    SCREENSHOT_DIR.mkdir(parents=True, exist_ok=True)

    safe_name = re.sub(r"[^A-Za-z0-9_-]+", "_", name).strip("_")[:80]
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    path = SCREENSHOT_DIR / f"{safe_name}_{timestamp}.png"

    driver.save_screenshot(str(path))
    return path
