package com.epam.saucedemo.steps;

import com.epam.saucedemo.config.Config;
import com.epam.saucedemo.driver.DriverManager;
import com.epam.saucedemo.pages.CartPage;
import com.epam.saucedemo.pages.CheckoutCompletePage;
import com.epam.saucedemo.pages.CheckoutInformationPage;
import com.epam.saucedemo.pages.CheckoutOverviewPage;
import com.epam.saucedemo.pages.InventoryPage;
import com.epam.saucedemo.pages.LoginPage;
import io.cucumber.java.en.Given;
import io.cucumber.java.en.Then;
import io.cucumber.java.en.When;

import java.math.BigDecimal;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;

import static org.testng.Assert.assertEquals;
import static org.testng.Assert.assertTrue;

/**
 * Step definitions: each method is linked to one Gherkin sentence of checkout.feature by its annotation text.
 * {string} and {int} in the sentence become the method's parameters.
 * The steps only call pages and check results; they never use locators. All the asserts are here.
 * Cucumber creates a new instance per scenario, so the fields below are scenario state.
 */
public class CheckoutSteps {

    // Every product added in this scenario with the price seen in the catalog (LinkedHashMap keeps the order)
    private final Map<String, BigDecimal> addedProducts = new LinkedHashMap<>();
    // The page the scenario is on at each moment
    private InventoryPage inventoryPage;
    private CartPage cartPage;
    private CheckoutInformationPage informationPage;
    private CheckoutOverviewPage overviewPage;
    private CheckoutCompletePage completePage;

    // Background: opens the site, logs in and checks the catalog title
    @Given("the user is logged in as {string}")
    public void theUserIsLoggedInAs(String username) {
        inventoryPage = new LoginPage(DriverManager.getDriver()).open().loginAs(username, Config.password());
        assertEquals(inventoryPage.title(), "Products", "User should land on the Products page after login");
    }

    // Saves the product price, then checks the cart number went up by one
    @When("the user adds {string} to the cart")
    public void theUserAddsToTheCart(String product) {
        addedProducts.put(product, inventoryPage.addToCart(product));
        assertEquals(inventoryPage.cartBadgeCount(), addedProducts.size(),
                "Cart badge count after adding '" + product + "'");
    }

    @When("the user opens the cart")
    public void theUserOpensTheCart() {
        cartPage = inventoryPage.openCart();
    }

    // If the product is missing, the message lists what the cart does contain
    @Then("the cart should contain {string}")
    public void theCartShouldContain(String product) {
        List<String> names = cartPage.productNames();
        assertTrue(names.contains(product), "Product '" + product + "' is not in the cart. Cart contains: " + names);
    }

    // "item(s)" matches both "1 item" and "2 items"
    @Then("the cart should contain {int} item(s)")
    public void theCartShouldContainItems(int expectedCount) {
        List<String> names = cartPage.productNames();
        assertEquals(names.size(), expectedCount, "Unexpected number of cart items: " + names);
    }

    @When("the user proceeds to checkout")
    public void theUserProceedsToCheckout() {
        informationPage = cartPage.checkout();
    }

    @When("the user fills in the checkout information with first name {string}, last name {string} and zip {string}")
    public void theUserFillsInTheCheckoutInformation(String firstName, String lastName, String zip) {
        informationPage.fillInformation(firstName, lastName, zip);
    }

    @When("the user continues to the order overview")
    public void theUserContinuesToTheOrderOverview() {
        overviewPage = informationPage.continueToOverview();
    }

    // Item total has no tax, so it must equal the sum of the prices seen in the catalog
    @Then("the item total should equal the sum of the added product prices")
    public void theItemTotalShouldEqualTheSumOfPrices() {
        BigDecimal expected = addedProducts.values().stream().reduce(BigDecimal.ZERO, BigDecimal::add);
        assertEquals(overviewPage.itemTotal(), expected, "Item total should equal the sum of " + addedProducts);
    }

    // UC-2 only: Total = Item total + Tax
    @Then("the total should equal the item total plus tax")
    public void theTotalShouldEqualItemTotalPlusTax() {
        BigDecimal itemTotal = overviewPage.itemTotal();
        BigDecimal tax = overviewPage.tax();
        assertEquals(overviewPage.total(), itemTotal.add(tax),
                "Total should equal item total " + itemTotal + " + tax " + tax);
    }

    @When("the user finishes the checkout")
    public void theUserFinishesTheCheckout() {
        completePage = overviewPage.finish();
    }

    // Last check: "Thank you for your order!"
    @Then("the confirmation message {string} should be displayed")
    public void theConfirmationMessageShouldBeDisplayed(String expectedMessage) {
        assertEquals(completePage.confirmationMessage(), expectedMessage, "Order confirmation message");
    }
}
