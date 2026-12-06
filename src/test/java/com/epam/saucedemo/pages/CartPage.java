package com.epam.saucedemo.pages;

import org.openqa.selenium.By;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.support.ui.ExpectedConditions;

import java.util.List;

/** Page object for the cart page. */
public class CartPage extends BasePage {

    // XPath, because it matches the exact visible text "Your Cart"; CSS cannot look at text
    private static final By TITLE = By.xpath("//span[@data-test='title' and text()='Your Cart']");
    // CSS: the name of every product inside a cart row
    private static final By ITEM_NAMES = By.cssSelector(".cart_item [data-test='inventory-item-name']");
    private static final By CHECKOUT_BUTTON = By.cssSelector("[data-test='checkout']");

    /** Checks that the browser is really on the cart page before anything else. */
    public CartPage(WebDriver driver) {
        super(driver);
        wait.until(ExpectedConditions.urlContains("cart.html"));
        waitVisible(TITLE);
    }

    /** Names of all products in the cart, so the steps can check them. */
    public List<String> productNames() {
        return textsOf(ITEM_NAMES);
    }

    /** Clicks Checkout and returns the next page: the information form. */
    public CheckoutInformationPage checkout() {
        log.info("Proceeding to checkout");
        click(CHECKOUT_BUTTON);
        return new CheckoutInformationPage(driver);
    }
}
