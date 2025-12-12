"""
E-commerce Cart Page Object
"""
from pages.base_page import BasePage
from playwright.async_api import Page


class CartPage(BasePage):
    """Page object for e-commerce cart and checkout page"""

    # Selectors
    CART_ITEMS = 'tr'
    PRODUCT_IN_CART = 'td'
    CHECKOUT_BUTTON = 'button[class*="checkout"]'
    PROCEED_BUTTON = 'button:has-text("Proceed")'
    COUNTRY_INPUT = 'input[placeholder*="country"]'
    COUNTRY_DROPDOWN = 'li a span'
    TERMS_CHECKBOX = 'input[type="checkbox"]'
    PURCHASE_BUTTON = 'input[value*="Purchase"]'
    SUCCESS_MESSAGE = '.alert-success'
    ORDER_ID = '.alert-success span'

    def __init__(self, page: Page):
        super().__init__(page)
        self.page = page

    async def wait_for_cart_page(self, timeout: int = 5000) -> None:
        """Wait for cart page to load"""
        await self.page.wait_for_load_state('networkidle', timeout=timeout)

    async def get_cart_items(self) -> list:
        """Get all items in cart"""
        items = []
        rows = await self.page.query_selector_all('tr')
        
        for row in rows:
            cells = await row.query_selector_all('td')
            if len(cells) > 0:
                # Extract product name from the first cell
                text = await cells[0].text_content()
                if text and text.strip():
                    items.append(text.strip())
        
        return items

    async def verify_product_in_cart(self, product_name: str) -> bool:
        """Verify if product exists in cart"""
        items = await self.get_cart_items()
        return any(product_name.lower() in item.lower() for item in items)

    async def proceed_to_checkout(self) -> None:
        """Click proceed to checkout button"""
        # Try to find and click proceed button
        buttons = await self.page.query_selector_all('button')
        for button in buttons:
            text = await button.text_content()
            if text and 'proceed' in text.lower():
                await button.click()
                break

    async def select_country(self, country_name: str) -> None:
        """Select country from dropdown"""
        try:
            # Try to find country input and fill it
            country_inputs = await self.page.query_selector_all('input')
            for inp in country_inputs:
                placeholder = await inp.get_attribute('placeholder')
                if placeholder and 'country' in placeholder.lower():
                    await inp.fill(country_name)
                    await inp.press('ArrowDown')
                    await inp.press('Enter')
                    break
        except:
            pass

    async def accept_terms(self) -> None:
        """Accept terms and conditions"""
        checkboxes = await self.page.query_selector_all('input[type="checkbox"]')
        if checkboxes:
            await checkboxes[0].check()

    async def complete_purchase(self) -> None:
        """Click purchase button"""
        buttons = await self.page.query_selector_all('input[type="submit"]')
        for button in buttons:
            value = await button.get_attribute('value')
            if value and 'purchase' in value.lower():
                await button.click()
                break

    async def is_order_successful(self) -> bool:
        """Check if order was placed successfully"""
        try:
            success_messages = await self.page.query_selector_all('.alert-success')
            return len(success_messages) > 0
        except:
            return False

    async def get_order_confirmation_message(self) -> str:
        """Get order confirmation message"""
        try:
            message = await self.get_text('.alert-success')
            return message if message else ""
        except:
            return ""
