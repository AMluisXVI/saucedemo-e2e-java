Feature: Checkout flow
  As a standard user of Swag Labs
  I want to buy products from the catalog
  So that I can complete an order end to end

  Background:
    Given the user is logged in as "standard_user"

  @UC-1
  Scenario Outline: Checkout with one product - <product>
    When the user adds "<product>" to the cart
    And the user opens the cart
    Then the cart should contain "<product>"
    And the cart should contain 1 item
    When the user proceeds to checkout
    And the user fills in the checkout information with first name "John", last name "Doe" and zip "12345"
    And the user continues to the order overview
    Then the item total should equal the sum of the added product prices
    When the user finishes the checkout
    Then the confirmation message "Thank you for your order!" should be displayed

    Examples:
      | product                  |
      | Sauce Labs Backpack      |
      | Sauce Labs Fleece Jacket |

  @UC-2
  Scenario Outline: Checkout with several products - <first product> and <second product>
    When the user adds "<first product>" to the cart
    And the user adds "<second product>" to the cart
    And the user opens the cart
    Then the cart should contain "<first product>"
    And the cart should contain "<second product>"
    And the cart should contain 2 items
    When the user proceeds to checkout
    And the user fills in the checkout information with first name "Jane", last name "Smith" and zip "54321"
    And the user continues to the order overview
    Then the item total should equal the sum of the added product prices
    And the total should equal the item total plus tax
    When the user finishes the checkout
    Then the confirmation message "Thank you for your order!" should be displayed

    Examples:
      | first product           | second product        |
      | Sauce Labs Backpack     | Sauce Labs Bike Light |
      | Sauce Labs Bolt T-Shirt | Sauce Labs Onesie     |
