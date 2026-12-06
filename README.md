# SauceDemo E2E Checkout Tests

End-to-end UI tests for <https://www.saucedemo.com/> covering the full flow from login to checkout. They run on **Chrome and Firefox in parallel**.

> A minimal version of the same project, with only Selenium, TestNG and Allure: <https://github.com/AMluisXVI/saucedemo-e2e-java-minimal>

| Area | Choice |
|---|---|
| Language | Java 17+ |
| Tool | Selenium WebDriver 4 (drivers resolved by Selenium Manager) |
| Approach | BDD with Cucumber (Gherkin Given / When / Then) |
| Runner | TestNG, which runs the suite once per browser in parallel (`testng.xml`) |
| Pattern | Page Object Model, plus Factory (`DriverFactory`) and a per-thread driver holder (`DriverManager`) |
| Locators | CSS selectors (`[data-test=...]`) and XPath (product cards by name, headers) |
| Reporting | Allure (`allure-cucumber7-jvm`), with a screenshot attached on failure |
| Logging | Log4j2, to the console and `target/logs/test-run.log`, each line tagged with its browser |

## Scenarios

`src/test/resources/features/checkout.feature`

- **UC-1, checkout with one item** (Scenario Outline, product parametrized): log in, add the product, check the cart, fill in the checkout info, check the item total, finish, check "Thank you for your order!".
- **UC-2, checkout with several items** (Scenario Outline, two products parametrized): same flow with two products. It also checks that the **item total equals the sum of both product prices** and that total = item total + tax.

Each Examples row runs on both browsers, so 4 scenarios × 2 browsers = 8 runs.

## Prerequisites

- JDK 17 or newer
- Maven 3.9+
- Google Chrome and Mozilla Firefox installed

You don't need to download chromedriver or geckodriver yourself: Selenium Manager fetches the version that matches each installed browser. The build sets `SE_SKIP_DRIVER_IN_PATH=true` so an outdated driver on your `PATH` is ignored.

## Running the tests

Both browsers in parallel, with visible windows:

```bash
mvn clean test
```

Headless (CI-friendly):

```bash
mvn clean test -Dheadless=true
```

Run only one use case by its Cucumber tag:

```bash
mvn clean test -Dcucumber.filter.tags="@UC-2"
```

A tag that matches no scenario fails the build.

To run a single browser, start `CucumberTestRunner` from the IDE (it uses `browser` from `config.properties`), or delete one `<test>` block from `testng.xml`.

### VS Code and Cursor

Install the extensions `redhat.java`, `vscjava.vscode-java-debug` and `vscjava.vscode-java-test`, open this folder, and pick an entry in *Run and Debug* (`.vscode/launch.json`): both browsers, Chrome only or Firefox only. The test button (▶) doesn't list `CucumberTestRunner`, so use these entries instead.

### Configuration

`src/test/resources/config.properties`. You can override any key with `-D<key>=<value>`.

| Key | Default | Meaning |
|---|---|---|
| `base.url` | `https://www.saucedemo.com/` | Application URL |
| `password` | `secret_sauce` | Public demo password |
| `browser` | `chrome` | Browser used when the run doesn't go through `testng.xml`. Ignored by `mvn test`, which always runs both |
| `headless` | `false` | Run browsers headless: `true` or `false` |
| `timeout.seconds` | `10` | Explicit wait timeout |

## Allure report

Each run writes results to `target/allure-results`. To build and open the report (the Allure CLI is downloaded automatically):

```bash
mvn allure:serve
```

Or build a static report into `target/site/allure-maven-plugin/index.html`:

```bash
mvn allure:report
```

In the report, the *Suites* tab groups runs by browser (CHROME / FIREFOX). Each test shows its `browser` and product parameters, the Gherkin steps, and a screenshot when it fails.

The *Categories* tab sorts failures by cause, using `src/test/resources/categories.json` (the Allure Maven plugin picks it up from the test classpath when it builds the report):

| Category | Matches |
|---|---|
| Assertion failures | a check in a step failed (`AssertionError`) |
| Element not found or not visible in time | `TimeoutException`, `NoSuchElementException`, `StaleElementReferenceException` |
| Browser or driver could not start | `SessionNotCreatedException` |
| Login or checkout form rejected | the login or information form showed an error |
| Site unreachable or too slow to load | the browser could not open the site, or it did not load in 30 s even after one retry |

The tab only lists failed or broken tests, so when every test passes it is empty.

## Project structure

```
├── pom.xml
├── testng.xml                       # one <test> per browser, parallel="tests"
├── .vscode/launch.json              # run entries for VS Code and Cursor
├── docs/                            # technical documentation (PDF, in Spanish) and its source
└── src/test
    ├── java/com/epam/saucedemo
    │   ├── config/Config.java       # config.properties + -D overrides
    │   ├── driver/                  # Browser enum, DriverFactory, DriverManager (ThreadLocal)
    │   ├── pages/                   # BasePage + one page object per screen
    │   ├── steps/CheckoutSteps.java # Gherkin step definitions + assertions
    │   ├── hooks/Hooks.java         # start/quit browser, failure screenshot
    │   ├── reporting/               # Allure listener: separates Chrome/Firefox results
    │   └── runners/CucumberTestRunner.java
    └── resources
        ├── features/checkout.feature
        ├── config.properties
        ├── log4j2.xml
        ├── categories.json          # failure groups for Allure
        ├── allure.properties
        └── META-INF/services/       # registers the Allure listener
```
