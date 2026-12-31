
import re
from pathlib import Path
from datetime import datetime


class ScreenshotUtility:

    SCREENSHOT_DIR = Path("reports/screenshots")

    @classmethod
    def capture_screenshot(cls, driver, test_name):

        try:
            # Create screenshot directory if it doesn't exist
            cls.SCREENSHOT_DIR.mkdir(
                parents=True,
                exist_ok=True
            )

            # Remove special characters from test name
            safe_name = re.sub(
                r"[^a-zA-Z0-9_-]",
                "_",
                test_name
            )

            # Generate timestamp
            timestamp = datetime.now().strftime(
                "%Y%m%d_%H%M%S_%f"
            )

            # Generate screenshot path
            screenshot_path = (
                cls.SCREENSHOT_DIR /
                f"{safe_name}_{timestamp}.png"
            )

            # Selenium screenshot
            if hasattr(driver, "save_screenshot"):
                driver.save_screenshot(
                    str(screenshot_path)
                )

            else:
                raise TypeError(
                    "Unsupported browser driver"
                )

            print(
                f"\nScreenshot saved: {screenshot_path}"
            )

            return str(screenshot_path)

        except Exception as error:
            print(
                f"\nScreenshot capture failed: {error}"
            )
            return None
