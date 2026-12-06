package com.epam.saucedemo.pages;

import org.openqa.selenium.By;
import org.openqa.selenium.WebDriver;

/** Page object for the checkout form: first name, last name and zip code. */
public class CheckoutInformationPage extends BasePage {

    private static final By FIRST_NAME = By.cssSelector("[data-test='firstName']");
    private static final By LAST_NAME = By.cssSelector("[data-test='lastName']");
    private static final By POSTAL_CODE = By.cssSelector("[data-test='postalCode']");
    private static final By CONTINUE_BUTTON = By.cssSelector("[data-test='continue']");

    public CheckoutInformationPage(WebDriver driver) {
        super(driver);
        waitVisible(FIRST_NAME);
    }

    /** Types the three fields. */
    public void fillInformation(String firstName, String lastName, String postalCode) {
        log.info("Filling checkout information: {} {}, {}", firstName, lastName, postalCode);
        type(FIRST_NAME, firstName);
        type(LAST_NAME, lastName);
        type(POSTAL_CODE, postalCode);
    }

    /** Clicks Continue. If the site shows an error (for example, a missing field), the step fails with that text. */
    public CheckoutOverviewPage continueToOverview() {
        click(CONTINUE_BUTTON);
        waitForPageOrFail("checkout-step-two.html", "Checkout form");
        return new CheckoutOverviewPage(driver);
    }
}
