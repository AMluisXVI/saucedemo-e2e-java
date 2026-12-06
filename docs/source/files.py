# (path, language, purpose, [(start snippet, end snippet or None, explanation)], note)
# Written for a beginner: short sentences, everyday words, and a "Dilo así" line to say out loud.
J='src/test/java/com/epam/saucedemo/'
R='src/test/resources/'
FILES=[
('A','Construcción y ejecución',[
('pom.xml','xml','Es la <b>lista de la compra</b> del proyecto. Maven la lee para saber qué librerías descargar, para qué versión de Java compilar y cómo lanzar las pruebas.',[
 ('<groupId>com.epam</groupId>','<name>','El "nombre y apellido" del proyecto. <b>groupId</b> es quién lo hace, <b>artifactId</b> cómo se llama y <b>version</b> su número de versión.'),
 ('<maven.compiler.release>','<log4j.version>','Ajustes generales. El código es para <b>Java 17</b> y aquí se guarda el número de versión de cada librería. Para actualizar una librería se cambia un solo número.'),
 ('<artifactId>selenium-java','<version>${selenium.version}','<b>Selenium</b>: la librería que maneja el navegador. Abre páginas, hace clic, escribe y lee textos.'),
 ('<artifactId>cucumber-java','<artifactId>cucumber-testng','<b>Cucumber</b>: permite escribir las pruebas como frases (Given, When, Then). La segunda pieza, cucumber-testng, deja que TestNG ejecute esas frases.'),
 ('<artifactId>testng','<version>${testng.version}','<b>TestNG</b>: el motor que ejecuta las pruebas y las corre a la vez. También trae los asserts, que son las comprobaciones.'),
 ('<artifactId>allure-cucumber7-jvm','<version>${allure.version}','<b>Allure</b>: guarda el resultado de cada paso para crear después el informe web.'),
 ('<artifactId>log4j-core','<artifactId>log4j-slf4j2-impl','<b>Log4j2</b>: la librería del log, el "diario" de lo que va pasando. La segunda pieza recoge también los mensajes de otras librerías, para que no se pierdan.'),
 ('<artifactId>maven-compiler-plugin',None,'El plugin que compila, es decir, convierte el código Java en algo que se puede ejecutar. Su versión está fija para que funcione igual en cualquier ordenador.'),
 ('<suiteXmlFiles>','</suiteXmlFiles>','<b>Surefire</b> es el plugin que lanza las pruebas. Aquí se le dice: "usa testng.xml", que es donde están los dos navegadores.'),
 ('<failIfNoTests>',None,'Si no se ejecuta ninguna prueba, el resultado es error. Pasa, por ejemplo, con una etiqueta mal escrita. Sin esta línea saldría "todo bien" sin haber probado nada.'),
 ('<environmentVariables>','</environmentVariables>','Pide a Selenium que no use un driver viejo que haya en el ordenador y que descargue el correcto. Evita un error real: un chromedriver antiguo no funciona con un Chrome nuevo.'),
 ('<artifactId>allure-maven','<reportVersion>','El plugin que crea el informe con <code>mvn allure:serve</code> o <code>mvn allure:report</code>. <b>reportVersion</b> es la versión de Allure que descarga.'),
],'<code>&lt;scope&gt;test&lt;/scope&gt;</code> significa "solo para pruebas". No hay carpeta <code>src/main</code> porque esto no es una aplicación: solo contiene pruebas.<br><b>Dilo así:</b> «El pom.xml es la lista de librerías. Con él, cualquiera descarga todo y ejecuta las pruebas con un solo comando.»'),
('testng.xml','xml','Le dice a TestNG qué ejecutar y cómo. Aquí se cumple el requisito de usar Chrome y Firefox a la vez.',[
 ('<suite name','<suite name','<b>parallel="tests"</b>: cada bloque &lt;test&gt; corre en su propio hilo, o sea, al mismo tiempo que el otro. <b>thread-count="2"</b>: dos hilos, uno por navegador.'),
 ('<test name="Chrome">','value="chrome"','Primer bloque: ejecuta las pruebas en <b>chrome</b>.'),
 ('<test name="Firefox">','value="firefox"','Segundo bloque: las mismas pruebas, ahora en <b>firefox</b>. No se copia ninguna prueba; solo cambia el valor.'),
],'¿Por qué <code>suiteBrowser</code> y no <code>browser</code>? Si alguien lanza con <code>-Dbrowser=firefox</code>, TestNG cambiaría los dos bloques a Firefox y Chrome no se probaría. Con otro nombre eso no pasa.<br><b>Dilo así:</b> «testng.xml tiene un bloque por navegador, y parallel="tests" hace que los dos corran a la vez.»'),
('.vscode/launch.json','json','Botones para lanzar las pruebas desde VS Code o Cursor sin escribir comandos.',[
 ('"name": "Chrome and Firefox','"args": "testng.xml -d','Botón 1: usa testng.xml, así que corren los dos navegadores a la vez.'),
 ('"name": "Chrome only"','"vmArgs": "-Dbrowser=chrome"','Botón 2: solo Chrome.'),
 ('"name": "Firefox only"','"vmArgs": "-Dbrowser=firefox"','Botón 3: solo Firefox.'),
],'<code>mainClass</code> es el programa que arranca TestNG. <code>$Test</code> añade las librerías de prueba. <code>-d target/test-output</code> guarda el informe propio de TestNG dentro de target.'),
('.gitignore','txt','Lista de lo que Git no debe guardar, porque se genera solo al ejecutar.',[
 ('target/',None,'Todo lo que crea Maven: clases compiladas, resultados, informe y logs.'),
 ('.idea/','*.iml','Ajustes de IntelliJ, que son propios de cada persona.'),
 ('.allure/',None,'La herramienta Allure, que se descarga sola.'),
],''),
]),
('B','Configuración y recursos',[
(R+'features/checkout.feature','gherkin','Las pruebas escritas como frases en inglés sencillo, en lenguaje <b>Gherkin</b>. Las puede leer cualquiera, aunque no programe. Es la base del enfoque BDD.',[
 ('Feature: Checkout flow','So that I can','La historia de usuario: quién es (un usuario), qué quiere (comprar) y para qué (terminar un pedido).'),
 ('Background:','Given the user is logged in','<b>Background</b>: pasos que se hacen antes de cada escenario. Aquí, el login. Se escribe una vez y sirve para todos.'),
 ('@UC-1','Scenario Outline: Checkout with one','<b>UC-1</b>. Un <b>Scenario Outline</b> es una plantilla: &lt;product&gt; es un hueco que se rellena con cada fila de la tabla Examples.'),
 ('When the user adds "<product>" to the cart','And the cart should contain 1 item','Añade el producto, abre el carrito y comprueba que el producto está y que hay solo uno.'),
 ('first name "John"','And the user continues','Rellena nombre, apellido y código postal, y pasa al resumen. La línea de antes entra en el checkout, que es el proceso de pago.'),
 ('      | product                  |','| Sauce Labs Fleece Jacket |','Los datos de UC-1: dos productos. Cada fila es una prueba distinta.'),
 ('@UC-2','Scenario Outline: Checkout with several','<b>UC-2</b>: el mismo recorrido, pero con dos productos a la vez.'),
 ('And the total should equal the item total plus tax',None,'Comprobación extra de UC-2: el total es la suma de los productos más el impuesto.'),
 ('      | first product           |','| Sauce Labs Bolt T-Shirt |','Dos parejas de productos. La cuenta: 2 + 2 = 4 escenarios, por 2 navegadores = <b>8 ejecuciones</b>.'),
],'<b>Given</b> (dado) prepara, <b>When</b> (cuando) hace algo y <b>Then</b> (entonces) comprueba. <b>And</b> (y) sigue con el mismo tipo que el paso anterior. <code>@UC-1</code> y <code>@UC-2</code> son etiquetas para ejecutar solo un caso.<br><b>Dilo así:</b> «La feature cuenta la compra en frases. Cada fila de Examples es una prueba más, sin escribir código nuevo.»'),
(R+'config.properties','properties','Valores que se pueden cambiar sin tocar el código, como un panel de ajustes.',[
 ('base.url',None,'La dirección de la web que se prueba.'),
 ('password=',None,'La contraseña de prueba. No es secreta: la propia web la muestra en la pantalla de login.'),
 ('browser=',None,'El navegador que se usa si se lanza sin testng.xml, por ejemplo desde el IDE.'),
 ('headless=false',None,'<b>false</b>: se ven las ventanas del navegador. <b>true</b>: corre sin ventanas, algo útil en servidores.'),
 ('timeout.seconds',None,'Cuántos segundos espera, como máximo, a que algo aparezca en la página.'),
],'Cualquier valor se puede cambiar al lanzar, sin editar el archivo: <code>mvn clean test -Dheadless=true</code>.'),
(R+'log4j2.xml','xml','Configura el log: qué forma tiene cada línea y dónde se escribe.',[
 ('<Property name="pattern">',None,'Forma de cada línea: hora, nivel (INFO, WARN…), navegador, clase y mensaje. <b>%X{browser}</b> pone el navegador de ese hilo, por ejemplo [CHROME].'),
 ('<Console name','</Console>','Escribe en la consola, para verlo mientras corre.'),
 ('<File name','</File>','Escribe también en target/logs/test-run.log. <b>append="false"</b>: cada ejecución empieza un archivo nuevo.'),
 ('<Root level="info">','</Root>','Nivel <b>info</b>: guarda los mensajes normales, los avisos y los errores, en los dos sitios.'),
],''),
(R+'categories.json','json','Ordena los fallos por tipo en la pestaña Categories de Allure. Así se ve rápido por qué falló algo.',[
 ('"Assertion failures','AssertionError','La web no hizo lo esperado: falló una comprobación. Allure lo marca <b>failed</b> (rojo).'),
 ('"Element not found','StaleElement','Un elemento no apareció a tiempo. Allure lo marca <b>broken</b> (amarillo): la prueba no pudo terminar. Las páginas que no cargan no entran aquí; van a la última categoría.'),
 ('"Browser or driver','SessionNotCreated','El navegador o su driver no pudieron arrancar.'),
 ('"Login or checkout form rejected"','(Login|Checkout form)','La web rechazó el login o el formulario y mostró un mensaje de error.'),
 ('"Site unreachable or too slow','neterror','No se pudo abrir la web (sin internet o web caída), o tardó más de 30 s incluso después de un reintento.'),
],'<code>traceRegex</code> y <code>messageRegex</code> son patrones de texto, llamados expresiones regulares, que Allure busca en el error. <code>(?s)</code> deja que el patrón abarque varias líneas. Si todo pasa, la pestaña sale vacía, y es lo normal.'),
(R+'allure.properties','properties','Dice a Allure en qué carpeta guardar los resultados.',[('allure.results.directory',None,'Dentro de target, así <code>mvn clean</code> los borra antes de cada ejecución.')],''),
(R+'META-INF/services/io.qameta.allure.listener.TestLifecycleListener','txt','Avisa a Allure de que existe un listener propio, BrowserAllureListener.',[('com.epam.saucedemo.reporting',None,'Es un mecanismo estándar de Java llamado ServiceLoader. El nombre del archivo dice qué se busca y dentro va la clase que lo ofrece. Allure lo lee solo al arrancar.')],''),
]),
('C','Configuración y driver (Java)',[
(J+'config/Config.java','java','Lee los valores de config.properties. Si al lanzar se pasa un valor con -D, ese valor gana.',[
 ('private static final Properties PROPERTIES','private static final Properties PROPERTIES','Carga el archivo una sola vez: la primera vez que alguien usa la clase.'),
 ('private Config()','    }','Constructor privado: nadie puede hacer <code>new Config()</code>. Solo se usan sus métodos <b>static</b>, que se llaman sin crear objetos.'),
 ('public static String get','return value.trim()','Busca primero un valor pasado con -D y, si no hay, el del archivo. Si no está en ningún sitio, falla con un mensaje que dice qué clave falta.'),
 ('public static String baseUrl','Integer.parseInt','Un método por ajuste, cada uno con su tipo: texto, sí o no (boolean) o número.'),
 ('private static Properties load','return properties;','Abre y lee el archivo. El <b>try-with-resources</b> cierra el archivo solo, aunque haya un error.'),
],''),
(J+'driver/Browser.java','java','Lista cerrada de navegadores permitidos: Chrome y Firefox.',[
 ('CHROME, FIREFOX','CHROME, FIREFOX','Los dos únicos valores. Un <b>enum</b> es una lista fija: si escribes mal un nombre en el código, ni siquiera compila.'),
 ('public static Browser from','Unsupported browser','Convierte el texto "chrome" o "Chrome" en el valor CHROME. Si el texto no vale, el error dice cuáles sí valen.'),
],''),
(J+'driver/DriverFactory.java','java','La <b>fábrica de navegadores</b>: le pides uno y te lo da ya configurado. Es el patrón <b>Simple Factory</b>.',[
 ('public static WebDriver create','};','El <b>switch</b> elige: con CHROME crea ChromeDriver y con FIREFOX, FirefoxDriver. Devuelve el tipo general <b>WebDriver</b>, así el resto del código no necesita saber cuál es. Todos los ajustes se dan antes de abrir el navegador: si algo fallara después, quedaría una ventana abierta.'),
 ('Duration PAGE_LOAD_TIMEOUT',None,'Una página tiene 30 segundos como máximo para cargar. Se aplica a los dos navegadores con <b>setPageLoadTimeout</b>.'),
 ('--window-size','--window-size','Chrome: ventana de 1920x1080, igual en cualquier pantalla.'),
 ('setExperimentalOption','leak_detection','Apaga el aviso de Chrome "cambia tu contraseña". Salía al entrar con la contraseña de prueba y tapaba los botones.'),
 ('private static FirefoxOptions','return options;','Firefox: mismo tamaño y, si se pide, sin ventana (headless).'),
],'No hay espera implícita: se queda en 0 y solo se usan esperas explícitas. Mezclar los dos tipos da tiempos de espera difíciles de prever.<br><b>Dilo así:</b> «DriverFactory es el único sitio que sabe crear navegadores. Si mañana quiero Edge, solo toco esta clase.»'),
(J+'driver/DriverManager.java','java','Guarda el navegador de cada hilo. Gracias a esto, Chrome y Firefox corren a la vez sin pisarse.',[
 ('ThreadLocal<Browser> BROWSER','ThreadLocal<WebDriver> DRIVER','<b>ThreadLocal</b> es como una taquilla por hilo: cada hilo guarda y saca solo lo suyo. El hilo de Chrome nunca ve el driver de Firefox.'),
 ('public static void setBrowser','    }','El runner guarda aquí qué navegador usa este hilo.'),
 ('public static void startDriver','DRIVER.set','Pone el nombre del navegador en el log, escribe "Starting…" y pide el navegador a la fábrica.'),
 ('public static WebDriver getDriver','return driver;','Devuelve el navegador de este hilo. Si no hay ninguno, da un error claro en vez de un NullPointerException, el típico error de "aquí no hay nada".'),
 ('public static void quitDriver','DRIVER.remove()','Cierra el navegador. El <b>finally</b> vacía la taquilla aunque el cierre falle.'),
],'<b>Dilo así:</b> «DriverManager le da a cada hilo su propio navegador, por eso las pruebas pueden correr en paralelo.»'),
]),
('D','Page Objects (Java)',[
(J+'pages/BasePage.java','java','La clase "madre" de todas las páginas. Tiene las esperas y acciones que todas usan, escritas una sola vez. Es <b>abstracta</b>: no se usa sola, solo a través de sus clases hijas.',[
 ('private static final By ERROR',None,'La dirección (locator) del cuadro de error rojo de la web. Lo usan varias pantallas, por eso está aquí.'),
 ('protected final Logger log','protected final WebDriverWait','Tres herramientas para las hijas: el log, el navegador (driver) y la espera (wait). <b>protected</b> significa que solo las ven las clases hijas.'),
 ('protected BasePage','Duration.ofSeconds','Recibe el navegador y prepara la espera con el máximo de la configuración, 10 segundos.'),
 ('protected WebElement waitVisible','    }','Espera a que el elemento se vea.'),
 ('protected void click','    }','Espera a que el botón se pueda pulsar y lo pulsa.'),
 ('protected void type','sendKeys','Espera el campo, lo vacía y escribe.'),
 ('protected String textOf','toList()','Lee el texto de un elemento, o de todos los que coinciden, en forma de lista.'),
 ('protected void waitForPageOrFail','rejected','Espera lo que pase primero: que cargue la página siguiente o que salga el cuadro de error. Si sale el error, la prueba falla y muestra su texto. Lo usan el login y el formulario de datos.'),
 ('protected static BigDecimal parsePrice','return new BigDecimal','Convierte "Item total: $39.98" en el número 39.98. Usa <b>BigDecimal</b> porque es exacto con dinero; con double, 7.99 + 49.99 da 57.980000000000004.'),
],'<b>Dilo así:</b> «BasePage evita repetir código: todas las páginas esperan y hacen clic de la misma forma.»'),
(J+'pages/LoginPage.java','java','La pantalla de login.',[
 ('private static final By USERNAME','By LOGIN_BUTTON','Dónde están el usuario, la contraseña y el botón. Los tres en CSS, con el atributo <b>data-test</b>. Son <b>private</b>: solo esta página los conoce.'),
 ('public LoginPage open','return this;','Abre la web y espera a que se vea el campo de usuario. Devuelve la misma página para poder encadenar: <code>open().loginAs(...)</code>.'),
 ('catch (TimeoutException e)','retrying once','Si la página no carga en 30 s, la pide otra vez y lo apunta en el log como aviso. Si vuelve a fallar, la prueba falla. Así un momento de red lenta no rompe la prueba.'),
 ('public InventoryPage loginAs','click(LOGIN_BUTTON)','Escribe usuario y contraseña y pulsa Login.'),
 ('waitForPageOrFail',None,'Espera la página de productos. Si la web dice que el login está mal, la prueba falla con ese mensaje.'),
 ('return new InventoryPage','return new InventoryPage','Devuelve la página siguiente: el catálogo.'),
],''),
(J+'pages/InventoryPage.java','java','El catálogo de productos.',[
 ('private static final By TITLE','By CART_BADGE','El título, el icono del carrito y el número rojo del carrito (badge), en CSS.'),
 ('PRODUCT_CARD =','normalize-space','<b>XPath</b> que busca la tarjeta de un producto por su nombre. <b>%s</b> es un hueco donde se pone ese nombre. CSS no puede buscar por el texto que se ve; por eso aquí hace falta XPath.'),
 ('By CARD_PRICE','By CARD_REMOVE_BUTTON','El precio y los botones, buscados <b>dentro</b> de esa tarjeta. El punto de ".//button" significa "busca desde aquí, no en toda la página".'),
 ('public BigDecimal addToCart','return price;','Busca la tarjeta, lee el precio, pulsa Add to cart y espera a que salga Remove, que es la prueba de que se añadió. Devuelve el precio para sumarlo después.'),
 ('public int cartBadgeCount','    }','El número del carrito. Si no hay número (carrito vacío), devuelve 0.'),
],''),
(J+'pages/CartPage.java','java','El carrito.',[
 ('private static final By TITLE','By CHECKOUT_BUTTON','El título, por XPath con el texto exacto "Your Cart". Los nombres y el botón, en CSS.'),
 ('public CartPage','waitVisible(TITLE)','Al crearse, comprueba que de verdad estamos en el carrito.'),
 ('public List<String> productNames','    }','Devuelve los nombres de los productos del carrito, para comprobarlos.'),
 ('public CheckoutInformationPage checkout','return new','Pulsa Checkout y devuelve el formulario de datos.'),
],''),
(J+'pages/CheckoutInformationPage.java','java','El formulario de nombre, apellido y código postal.',[
 ('By FIRST_NAME','By CONTINUE_BUTTON','Los tres campos y el botón Continue, en CSS.'),
 ('public void fillInformation','type(POSTAL_CODE','Rellena los tres campos.'),
 ('public CheckoutOverviewPage continueToOverview','return new','Pulsa Continue y espera el resumen. Si la web muestra un error, por ejemplo porque falta un dato, la prueba falla con ese mensaje.'),
],''),
(J+'pages/CheckoutOverviewPage.java','java','El resumen del pedido, con los precios.',[
 ('By ITEM_TOTAL','By FINISH_BUTTON','Los tres importes en CSS y el botón Finish en XPath.'),
 ('public BigDecimal itemTotal','return parsePrice(textOf(TOTAL))','Lee los tres importes como números: la suma de productos (Item total), el impuesto (Tax) y el total.'),
 ('public CheckoutCompletePage finish','return new','Pulsa Finish para terminar la compra.'),
],''),
(J+'pages/CheckoutCompletePage.java','java','La pantalla final, la del "Thank you for your order!".',[
 ('By COMPLETE_HEADER','By COMPLETE_HEADER','El título de confirmación, en XPath.'),
 ('public String confirmationMessage','    }','Devuelve el texto. La página no decide si está bien: eso lo hace el step con un assert.'),
],''),
]),
('E','Cucumber, reporte y runner (Java)',[
(J+'steps/CheckoutSteps.java','java','Une cada frase del .feature con código Java. Aquí están <b>todas las comprobaciones (asserts)</b>.',[
 ('private final Map<String, BigDecimal> addedProducts','completePage;','Lo que el escenario recuerda: los productos añadidos con su precio y la página actual. Cucumber crea un objeto nuevo por escenario, así nada se mezcla entre pruebas.'),
 ('@Given("the user is logged in','"User should land','Hace login y comprueba que el título es "Products".'),
 ('@When("the user adds','"Cart badge count','Añade el producto, guarda su precio y comprueba el número del carrito. <b>{string}</b> recoge el texto que va entre comillas en la frase.'),
 ('@Then("the cart should contain {string}")','is not in the cart','Comprueba que el producto está en el carrito. Si no está, el mensaje dice qué hay.'),
 ('@Then("the cart should contain {int} item(s)")','Unexpected number','Comprueba cuántos productos hay. <b>item(s)</b> acepta "item" e "items".'),
 ('@Then("the item total should equal','"Item total should equal','Suma los precios vistos en el catálogo y los compara con Item total.'),
 ('@Then("the total should equal','"Total should equal','Comprueba que total = Item total + impuesto.'),
 ('@Then("the confirmation message','"Order confirmation message"','Comprueba el mensaje "Thank you for your order!".'),
],'Un step solo dirige: llama a las páginas y comprueba. No sabe dónde están los botones; eso lo saben las páginas.<br><b>Dilo así:</b> «Los steps traducen cada frase a acciones y comprueban el resultado con asserts que explican qué falló.»'),
(J+'hooks/Hooks.java','java','Código que corre solo, antes y después de cada escenario.',[
 ('@Before','LOG.info("=== Scenario started','<b>@Before</b>: antes de cada escenario abre un navegador nuevo y limpio. Así ninguna prueba depende de otra.'),
 ('if (scenario.isFailed()','"Failure screenshot"','Si el escenario falló, hace una captura de pantalla y la pega en el informe.'),
 ('catch (WebDriverException','Could not take','Si la captura falla, lo apunta en el log sin tapar el error original.'),
 ('} finally {','scenario.getStatus()','<b>finally</b>: cierra el navegador <b>siempre</b>, pase lo que pase, y apunta el resultado.'),
],''),
(J+'reporting/BrowserAllureListener.java','java','Añade el nombre del navegador a cada resultado de Allure. Es un <b>listener</b>: una clase que "escucha" y reacciona cuando Allure avisa. Es el patrón Observer.',[
 ('public void beforeTestStop','String browser','Allure llama a este método justo antes de cerrar cada test.'),
 ('setName','createParentSuiteLabel','Añade el navegador al nombre, al identificador, a los parámetros y al grupo.'),
],'Sin esto, Chrome y Firefox tendrían el mismo identificador y Allure pensaría que es el mismo test repetido: se verían 4 en vez de 8.'),
(J+'runners/CucumberTestRunner.java','java','El punto de arranque: conecta TestNG con Cucumber.',[
 ('@CucumberOptions','AllureCucumber7Jvm"','Dónde están las frases (features), dónde está el código que las une (<b>glue</b>: steps y hooks) y qué informes generar.'),
 ('public class CucumberTestRunner','public class CucumberTestRunner','Hereda de AbstractTestNGCucumberTests, que convierte cada escenario en un test que TestNG sabe ejecutar.'),
 ('@BeforeClass','DriverManager.setBrowser','<b>@BeforeClass</b>: antes de empezar, recibe el navegador de testng.xml. <b>@Optional</b>: si no llega ninguno, usa el de config.properties.'),
],''),
]),
]
