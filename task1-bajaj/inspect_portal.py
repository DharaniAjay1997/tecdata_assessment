from playwright.sync_api import sync_playwright


URL = "https://ecare.bajajgeneral.com"


with sync_playwright() as p:

    browser = p.chromium.launch(
        headless=True
    )

    page = browser.new_page(
        viewport={
            "width": 1440,
            "height": 900
        }
    )

    print(f"Opening: {URL}")

    page.goto(
        URL,
        wait_until="domcontentloaded",
        timeout=30000
    )

    page.wait_for_timeout(5000)

    print("\nCurrent URL:")
    print(page.url)

    print("\nPage title:")
    print(page.title())

    print("\n=== INPUTS ===")

    inputs = page.locator("input")

    for i in range(inputs.count()):

        element = inputs.nth(i)

        print(f"\nInput {i}")

        for attribute in [
            "type",
            "name",
            "id",
            "placeholder",
            "aria-label",
            "formcontrolname",
            "autocomplete",
        ]:

            print(
                f"  {attribute}:",
                element.get_attribute(attribute)
            )

    print("\n=== BUTTONS ===")

    buttons = page.locator("button")

    for i in range(buttons.count()):

        button = buttons.nth(i)

        print(f"\nButton {i}")

        print(
            "  text:",
            button.inner_text()
        )

        for attribute in [
            "type",
            "id",
            "name",
            "aria-label",
            "class",
        ]:

            print(
                f"  {attribute}:",
                button.get_attribute(attribute)
            )

    print("\n=== TEXT ===")

    print(
        page.locator("body").inner_text()[:5000]
    )

    print("\n=== SCREENSHOT ===")

    page.screenshot(
        path="/automation/screenshots/bajaj_login.png",
        full_page=True
    )

    print(
        "Screenshot saved to "
        "/automation/screenshots/bajaj_login.png"
    )

    browser.close()