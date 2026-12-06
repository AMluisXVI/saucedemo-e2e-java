package com.epam.saucedemo.pages;

import org.openqa.selenium.By;
import org.openqa.selenium.WebDriver;

/** Page object for the last page, the one with "Thank you for your order!". */
public class CheckoutCompletePage extends BasePage {

    // XPath on the h2 heading of the page
    private static final By COMPLETE_HEADER = By.xpath("//h2[@data-test='complete-header']");

    public CheckoutCompletePage(WebDriver driver) {
        super(driver);
        waitVisible(COMPLETE_HEADER);
    }

    /** Returns the message. The page does not decide if it is right: the step checks it with an assert. */
    public String confirmationMessage() {
        return textOf(COMPLETE_HEADER);
    }
}
