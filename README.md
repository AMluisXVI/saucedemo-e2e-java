<div align="center">

<img src=".github/readme/header.svg" width="100%" alt="SauceDemo E2E checkout tests (Java + Selenium + Cucumber)"/>

![Java](https://img.shields.io/badge/Java-17-E76F00?style=flat-square&logo=openjdk&logoColor=E76F00&labelColor=000000) ![Selenium](https://img.shields.io/badge/Selenium-WebDriver_4-43B02A?style=flat-square&logo=selenium&logoColor=43B02A&labelColor=000000) ![Cucumber](https://img.shields.io/badge/Cucumber-BDD-23D96C?style=flat-square&logo=cucumber&logoColor=23D96C&labelColor=000000) ![TestNG](https://img.shields.io/badge/TestNG-parallel-ffb86c?style=flat-square&labelColor=000000) ![Allure](https://img.shields.io/badge/Allure-8%2F8_passed-39d353?style=flat-square&labelColor=000000)

</div>

End-to-end UI tests for [saucedemo.com](https://www.saucedemo.com/) that cover the whole flow from login to a finished order. The suite is written in Java with Selenium WebDriver, Cucumber (BDD) and TestNG, and runs on **Chrome and Firefox in parallel**.

**Highlights:** 4 Gherkin scenarios × 2 browsers = 8 runs · Page Object Model + Factory + per-thread driver · CSS and XPath locators · price checks (item total and tax) · Allure report with failure categories and screenshots · Log4j2 logs per browser · [technical documentation (PDF, Spanish)](docs/Documentacion-SauceDemo-E2E.pdf).

> There is also a **minimal version** of the same task, with only Selenium, TestNG and Allure: [saucedemo-e2e-java-minimal](https://github.com/AMluisXVI/saucedemo-e2e-java-minimal).

<a id="test-cases"></a>
<img src=".github/readme/s01.svg" width="100%" alt="Test cases"/>


Scenarios live in `src/test/resources/features/checkout.feature`.

| Use case | Scenario | What it checks |
|---|---|---|
| **UC-1** | Checkout with one product (Scenario Outline, product parametrized) | Log in as `standard_user`, add the product, check the cart, fill in the checkout info, check the item total, finish and see "Thank you for your order!" |
| **UC-2** | Checkout with several products (Scenario Outline, two products parametrized) | Same flow with two products. It also checks that the **item total equals the sum of both prices** and that **total = item total + tax** |

Each `Examples` row runs on both browsers: 4 scenarios × 2 browsers = 8 runs, all passing in the last Allure report.

<a id="design"></a>
<img src=".github/readme/s02.svg" width="100%" alt="Design"/>


| Area | Choice |
|---|---|
| Language | Java 17+ |
| Tool | Selenium WebDriver 4 (drivers resolved by Selenium Manager) |
| Approach | BDD with Cucumber (Gherkin Given / When / Then) |
| Runner | TestNG, which runs the suite once per browser in parallel (`testng.xml`) |
| Pattern | Page Object Model, plus Factory (`DriverFactory`) and a per-thread driver holder (`DriverManager`) |
| Locators | CSS selectors (`[data-test=...]`) and XPath (product cards by name, headers) |
| Waits | Explicit waits only (`BasePage`), implicit wait kept at 0 |
| Reporting | Allure (`allure-cucumber7-jvm`), with a screenshot attached on failure |
| Logging | Log4j2, to the console and `target/logs/test-run.log`, each line tagged with its browser |

<a id="project-structure"></a>
<img src=".github/readme/s03.svg" width="100%" alt="Project structure"/>


```
├── pom.xml
├── testng.xml                       # one <test> per browser, parallel="tests"
├── .vscode/launch.json              # run entries for VS Code and Cursor
├── docs/                            # technical documentation (PDF, Spanish) and its source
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

<a id="run-locally"></a>
<img src=".github/readme/s04.svg" width="100%" alt="Run locally"/>


**Requirements:** JDK 17 or newer, Maven 3.9+, Google Chrome and Mozilla Firefox. You don't need to download chromedriver or geckodriver: Selenium Manager fetches the version that matches each installed browser. The build sets `SE_SKIP_DRIVER_IN_PATH=true` so an outdated driver on your `PATH` is ignored.

```bash
mvn clean test                                   # Chrome + Firefox in parallel, visible windows
mvn clean test -Dheadless=true                   # headless (CI-friendly)
mvn clean test -Dcucumber.filter.tags="@UC-2"    # one use case by its Cucumber tag
```

A tag that matches no scenario fails the build. To run a single browser, start `CucumberTestRunner` from the IDE (it uses `browser` from `config.properties`), or delete one `<test>` block from `testng.xml`.

**VS Code and Cursor:** install `redhat.java`, `vscjava.vscode-java-debug` and `vscjava.vscode-java-test`, open the folder and pick an entry in *Run and Debug* (`.vscode/launch.json`): both browsers, Chrome only or Firefox only. The test button (▶) doesn't list `CucumberTestRunner`, so use these entries instead.

**Configuration** lives in `src/test/resources/config.properties`. Any key can be overridden with `-D<key>=<value>`.

| Key | Default | Meaning |
|---|---|---|
| `base.url` | `https://www.saucedemo.com/` | Application URL |
| `password` | `secret_sauce` | Public demo password |
| `browser` | `chrome` | Browser used when the run doesn't go through `testng.xml`. Ignored by `mvn test`, which always runs both |
| `headless` | `false` | Run browsers headless: `true` or `false` |
| `timeout.seconds` | `10` | Explicit wait timeout |

<a id="allure-report"></a>
<img src=".github/readme/s05.svg" width="100%" alt="Allure report"/>


```bash
mvn allure:serve     # build the report and open it (the Allure CLI is downloaded automatically)
mvn allure:report    # static report in target/site/allure-maven-plugin/index.html
```

The *Suites* tab groups runs by browser (CHROME / FIREFOX). Each test shows its `browser` and product parameters, the Gherkin steps, and a screenshot when it fails.

| Overview | Test detail |
|---|---|
| ![Allure overview](docs/source/img/overview.png) | ![Allure test detail](docs/source/img/test.png) |

The *Categories* tab sorts failures by cause, using `src/test/resources/categories.json`:

| Category | Matches |
|---|---|
| Assertion failures | a check in a step failed (`AssertionError`) |
| Element not found or not visible in time | `TimeoutException`, `NoSuchElementException`, `StaleElementReferenceException` |
| Browser or driver could not start | `SessionNotCreatedException` |
| Login or checkout form rejected | the login or information form showed an error |
| Site unreachable or too slow to load | the browser could not open the site, or it did not load in 30 s even after one retry |

The tab only lists failed or broken tests, so when every test passes it is empty.

<a id="documentation"></a>
<img src=".github/readme/s06.svg" width="100%" alt="Documentation"/>


[`docs/Documentacion-SauceDemo-E2E.pdf`](docs/Documentacion-SauceDemo-E2E.pdf) explains the task, the design decisions, how to run the suite and how to read the report (in Spanish). Its source is in `docs/source/`.

<br>

<div align="center">

<a href="https://github.com/AMluisXVI"><img src="https://img.shields.io/badge/MORE_PROJECTS-000000?style=flat-square&logo=github&logoColor=e6edf3"/></a>
<a href="https://amluisxvi.github.io"><img src="https://img.shields.io/badge/PORTFOLIO-000000?style=flat-square&logo=googlechrome&logoColor=ffb86c"/></a>
<a href="https://www.linkedin.com/in/amluis16/"><img src="https://img.shields.io/badge/LINKEDIN-000000?style=flat-square&logo=linkedin&logoColor=58a6ff"/></a>

<br><br>
<img src=".github/readme/footer.svg" width="100%"/>

</div>
