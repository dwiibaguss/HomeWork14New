"""
Hooks behave: dijalankan otomatis sebelum/sesudah fitur, skenario, dan step.

- Satu browser baru untuk setiap skenario (skenario tidak saling memengaruhi).
- Screenshot otomatis jika ada step yang gagal (reports/screenshots/).
- Browser selalu ditutup setelah skenario selesai.
"""

import sys
from pathlib import Path

# Pastikan root project ada di sys.path agar "pages", "config", "utils"
# bisa di-import dari step definitions.
PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from utils.driver_factory import create_driver  # noqa: E402
from utils.screenshot_helper import take_screenshot  # noqa: E402


def before_all(context):
    (PROJECT_ROOT / "reports").mkdir(exist_ok=True)


def before_scenario(context, scenario):
    context.driver = create_driver()


def after_step(context, step):
    if step.status.name != "failed":
        return

    driver = getattr(context, "driver", None)
    if driver is None:
        return

    path = take_screenshot(driver, f"{context.scenario.name}_{step.name}")

    # Lampirkan ke laporan Allure jika allure-behave dipakai
    try:
        import allure
        from allure_commons.types import AttachmentType

        allure.attach.file(
            str(path),
            name=step.name,
            attachment_type=AttachmentType.PNG,
        )
    except Exception:
        pass


def after_scenario(context, scenario):
    driver = getattr(context, "driver", None)
    if driver is not None:
        driver.quit()
        context.driver = None
