package com.epam.saucedemo.pages;

import org.openqa.selenium.By;
import org.openqa.selenium.WebDriver;

import java.math.BigDecimal;

/** Page object for the order overview, where the prices are shown. */
public class CheckoutOverviewPage extends BasePage {

    // Item total = sum of the products, Tax = the tax, Total = Item total + Tax
    private static final By ITEM_TOTAL = By.cssSelector("[data-test='subtotal-label']");
    private static final By TAX = By.cssSelector("[data-test='tax-label']");
    private static final By TOTAL = By.cssSelector("[data-test='total-label']");
    private static final By FINISH_BUTTON = By.xpath("//button[@data-test='finish']");

    public CheckoutOverviewPage(WebDriver driver) {
        super(driver);
        waitVisible(TOTAL);
    }

    // The three amounts as numbers, for example "Item total: $39.98" -> 39.98

    public BigDecimal itemTotal() {
        return parsePrice(textOf(ITEM_TOTAL));
    }

    public BigDecimal tax() {
        return parsePrice(textOf(TAX));
    }

    public BigDecimal total() {
        return parsePrice(textOf(TOTAL));
    }

    /** Clicks Finish and returns the last page. */
    public CheckoutCompletePage finish() {
        log.info("Finishing the checkout");
        click(FINISH_BUTTON);
        return new CheckoutCompletePage(driver);
    }
}
