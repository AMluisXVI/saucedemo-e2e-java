import html,re,sys,json,os,datetime
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from files import FILES
D=os.path.dirname(os.path.abspath(__file__)); e=html.escape
PAGES=json.load(open(D+'/pages.json')) if os.path.exists(D+'/pages.json') else {}
KW=r'\b(package|import|public|private|protected|static|final|class|enum|abstract|extends|implements|return|new|if|else|try|catch|finally|throw|switch|case|default|void|boolean|int|byte|super|this|null|true|false)\b'
PAT={'java':r'(?P<c>//.*|/\*\*.*|^\s*\*.*)|(?P<s>"(?:[^"\\]|\\.)*")|(?P<a>@\w+)|(?P<k>'+KW[0:]+')',
'xml':r'(?P<c><!--.*?(?:-->|$)|^\s+even if an outdated.*)|(?P<s>"[^"]*")|(?P<k></?[\w:.!?-]+|/?>)',
'json':r'(?P<k>"[^"]*"(?=\s*:))|(?P<s>"(?:[^"\\]|\\.)*")','properties':r'(?P<c>^#.*)|(?P<k>^[\w.]+(?==))',
'gherkin':r'(?P<a>@[\w-]+)|(?P<s>"[^"]*")|(?P<k>^\s*(?:Feature|Background|Scenario Outline|Examples):|^\s*(?:Given|When|Then|And)\b)','txt':r'(?P<k>$^)'}
def hl(line,lang):
    out='';pos=0
    for m in re.finditer(PAT[lang],line):
        if m.end()==m.start(): continue
        out+=e(line[pos:m.start()])+f'<i class="{m.lastgroup if m.lastgroup in "csak" else "k"}">{e(m.group())}</i>'; pos=m.end()
    return out+e(line[pos:])
def code(path,lang):
    L=open(path).read().rstrip('\n').split('\n')
    return f'<div class="code{" short" if len(L)<32 else ""}">'+''.join(f'<div class="l"><span class="n">{i}</span><span class="t">{hl(x,lang) or " "}</span></div>' for i,x in enumerate(L,1))+'</div>'
def rng(path,a,b):
    L=open(path).read().split('\n')
    def find(text,start):
        for k in range(start,len(L)):
            if text in L[k]: return k
        sys.exit(f'{path}: text not found: {text!r}. Update it in docs/source/files.py')
    i=find(a,0); j=find(b,i) if b else i
    return f'{i+1}' if i==j else f'{i+1}–{j+1}'
def table(head,rows,cls='',w=None):
    cg='<colgroup>'+''.join(f'<col style="width:{x}%">' for x in w)+'</colgroup>' if w else ''
    return f'<table class="{cls or ("keep" if len(rows)<14 else "")}">{cg}<thead><tr>'+''.join(f'<th>{h}</th>' for h in head)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in rows)+'</tbody></table>'
# Every file of the project must be explained, or the counts in the text would be wrong.
missing={os.path.join(r,f) for r,_,fs in os.walk('src') for f in fs}-{p for _,_,fs in FILES for p,*_ in fs}
if missing: sys.exit(f'Not documented in docs/source/files.py: {sorted(missing)}')
MES='enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre'.split()
HOY=datetime.date.today()
TOC=[]
def h1(n,t): TOC.append((1,f's{n}',f'{n}. {t}')); return f'<h1 id="s{n}" class="{"flow" if n in (3,12,13) else ""}"><span>{n}</span>{t}</h1>'
def h2(i,t,toc=True):
    if toc: TOC.append((2,i,t))
    return f'<h2 id="{i}">{t}</h2>'
c=lambda s:f'<code>{e(s)}</code>'
B=[]
B+= [h1(1,'Qué es este proyecto'),
'<p>Es un proyecto de <b>pruebas automáticas</b>. Un programa abre la tienda de práctica <b>saucedemo.com</b> en un navegador de verdad y hace lo mismo que haría un comprador: entra con su usuario, añade productos, mira el carrito, escribe sus datos y termina el pedido. Por el camino comprueba que cada paso sale bien.</p>',
'<p>Las mismas pruebas corren <b>en Chrome y en Firefox al mismo tiempo</b>. Al terminar quedan un informe visual (Allure) y un archivo de log que cuenta paso a paso lo que pasó.</p>',
'<p class="note"><b>En una frase:</b> «Es un robot que compra en saucedemo.com en dos navegadores a la vez y avisa si algo no sale como debería.»</p>',
'<div class="kpis"><div><b>2</b>casos de uso</div><div><b>4</b>escenarios</div><div><b>2</b>navegadores</div><div><b>8</b>ejecuciones</div><div><b>8 de 8</b>en verde</div></div>',
'<p class="sm">Última ejecución documentada: 24 de noviembre de 2026, sin ventanas (headless), 8 tests, 0 fallos, 24 segundos según Allure. Las capturas y el log son de esa ejecución.</p>',
h2('req','Lo que pedía la tarea y dónde está'),
table(['Lo que se pedía','Cómo se hizo','Dónde mirar'],[
['UC-1: comprar un producto','Una prueba con el producto como dato; se prueba con 2 productos','checkout.feature'],
['UC-2: comprar varios productos','La misma prueba con dos productos; se prueba con 2 parejas','checkout.feature'],
['Usar Selenium WebDriver','Selenium 4.53.0','pom.xml, DriverFactory.java'],
['Chrome y Firefox a la vez','TestNG abre un hilo por navegador, y cada hilo tiene su propio navegador','testng.xml, DriverManager.java'],
['Page Object Model','Una clase por pantalla (6) y una clase madre','pages/'],
['Locators CSS y XPath','17 CSS y 6 XPath','pages/'],
['Informe Allure','Pasos, capturas y fallos ordenados por tipo','pom.xml, Hooks.java, categories.json'],
['README con instrucciones','Cómo ejecutar, configurar y ver el informe','README.md'],
['BDD (criterio de evaluación)','Pruebas escritas como frases Given, When, Then','checkout.feature, CheckoutSteps.java'],
],w=[28,42,30]),
h1(2,'Ideas básicas antes de empezar'),
'<p>Si es la primera vez que ves un proyecto así, lee esta parte primero. Cada idea va con un ejemplo de la vida diaria o del propio proyecto.</p>']
IDEAS=[('Prueba automática','Un programa que usa la web por ti y revisa que todo salga bien. Es como un robot que repite la misma compra sin cansarse y sin saltarse pasos.','Ejemplo: en vez de comprar a mano una mochila cada día para ver si la tienda funciona, lanzas un comando y el robot lo hace en segundos.'),
('Prueba E2E (de extremo a extremo)','Se prueba el recorrido completo, del principio al final, como lo haría una persona.','Ejemplo: desde escribir el usuario hasta ver "Thank you for your order!".'),
('Selenium WebDriver','La librería que mueve el navegador desde Java: abre páginas, escribe, hace clic y lee textos. Es el mando a distancia del navegador.','Ejemplo: <code>driver.get(url)</code> abre una página.'),
('Driver del navegador','Un programa pequeño que traduce las órdenes de Selenium al idioma de cada navegador: chromedriver para Chrome y geckodriver para Firefox.','Aquí no hay que instalarlos: Selenium Manager descarga el correcto.'),
('Locator','La "dirección" de un elemento en la página, para que Selenium lo encuentre. Se escribe en CSS o en XPath.','Ejemplo: <code>[data-test=\'login-button\']</code> significa "el elemento cuyo data-test es login-button".'),
('CSS o XPath','CSS es corto y fácil de leer. XPath es más largo, pero puede buscar por el texto que se ve en pantalla, y CSS no.','Ejemplo: solo XPath puede decir "la tarjeta que contiene el texto Sauce Labs Backpack".'),
('Espera explícita','La web tarda un poco en mostrar las cosas. En vez de esperar un tiempo fijo, la prueba espera hasta que el elemento aparece, con un máximo de 10 segundos.','Es como esperar el autobús: te subes cuando llega, no a una hora fija.'),
('Assert (comprobación)','Una línea que compara lo que hay con lo que debería haber. Si no coinciden, la prueba falla y explica por qué.','Ejemplo: «esperaba "Products" y encontré otra cosa».'),
('BDD, Gherkin y Cucumber','BDD es escribir las pruebas como frases sobre lo que hace el usuario. Gherkin es el formato de esas frases: Given (dado), When (cuando), Then (entonces). Cucumber es la herramienta que une cada frase con un método Java.','Ejemplo: <i>When the user adds "Sauce Labs Backpack" to the cart</i>.'),
('Page Object Model (POM)','Una clase Java por cada pantalla de la web. Cada clase sabe dónde están sus botones y qué se puede hacer en ella.','Es como tener un manual por cada habitación de la casa: si cambia un botón, se corrige en un solo manual.'),
('Hilo y paralelo','Un hilo es una tarea que corre al mismo tiempo que otra. Aquí hay dos hilos: uno usa Chrome y el otro Firefox.','Es como dos cajeros atendiendo a la vez: cada uno con su cliente, sin mezclarse.'),
('Maven','La herramienta que descarga las librerías y lanza las pruebas con un comando. El archivo pom.xml es su lista de la compra.','Ejemplo: <code>mvn clean test</code>.'),
('TestNG','El motor que ejecuta las pruebas, las cuenta y las corre en paralelo.','Su archivo de ajustes es testng.xml.'),
('Allure','Crea un informe web con cada prueba, sus pasos, cuánto tardó y una captura si algo falló.','Se abre con <code>mvn allure:serve</code>.'),
('Log','Un diario donde el programa apunta lo que hace, línea a línea, con la hora.','Ejemplo: <code>INFO [CHROME] LoginPage - Logging in as \'standard_user\'</code>.')]
B+=['<div class="qa"><p class="q">'+t+'</p><p>'+d+'</p><p class="ej">'+x+'</p></div>' for t,d,x in IDEAS]
B+=['<p class="note"><b>Cómo encaja todo:</b> Maven arranca TestNG. TestNG abre dos hilos, uno con Chrome y otro con Firefox. En cada hilo, Cucumber lee las frases del archivo .feature y cada frase llama a un método de los steps. El step usa las páginas, y las páginas usan Selenium para mover el navegador. Al final, Allure y el log cuentan lo que pasó.</p>',
h1(3,'Herramientas usadas'),
table(['Herramienta','Versión','Qué hace, en simple'],[
['Java','17 (compila)','El lenguaje del proyecto. Se probó ejecutando con Java 25.'],
['Maven','3.9','Descarga las librerías y lanza todo con <code>mvn clean test</code>.'],
['Selenium WebDriver','4.53.0','Mueve el navegador. Lo pide la tarea.'],
['Cucumber','7.34.9','Une las frases Gherkin con el código Java.'],
['TestNG','7.12.0','Ejecuta las pruebas y las corre a la vez en los dos navegadores.'],
['Allure','2.35.6','Crea el informe con pasos, datos y capturas.'],
['Log4j2','2.26.1','Escribe el log, con el navegador en cada línea.'],
],w=[22,15,63]),
h1(4,'Cómo está organizado'),
'<p>El proyecto está dividido en <b>capas</b>: cada una hace un solo trabajo y usa la de abajo. Piensa en un restaurante:</p>',
'<div class="layers"><div><b>1. Feature</b><span>El pedido escrito por el cliente: qué se prueba, en frases (checkout.feature)</span></div><div><b>2. Steps</b><span>El camarero: lee el pedido, lo pasa a la cocina y revisa el plato antes de servirlo (CheckoutSteps)</span></div><div><b>3. Page Objects</b><span>Los cocineros: cada uno conoce su puesto, o sea, su pantalla y sus botones (LoginPage … CheckoutCompletePage)</span></div><div><b>4. Driver</b><span>La cocina encendida: crea y guarda el navegador de cada hilo (DriverManager y DriverFactory)</span></div><div><b>5. Selenium</b><span>Las manos que hacen el trabajo en Chrome y Firefox</span></div></div>',
'<p>La ventaja: si la web cambia un botón, solo se corrige una página. Las frases y los steps no se tocan.</p>',
'<p class="sm">Alrededor de las capas hay cuatro ayudantes: <b>Config</b> (los ajustes), <b>Hooks</b> (abren y cierran el navegador), <b>BrowserAllureListener</b> (pone el navegador en el informe) y <b>CucumberTestRunner</b> (el arranque).</p>',
h2('flow','Qué pasa al escribir mvn clean test'),
'<ol><li>Maven borra la carpeta <code>target/</code>, descarga lo que falte y compila.</li><li>Surefire lee <code>testng.xml</code> y abre dos hilos: uno para Chrome y otro para Firefox.</li><li>En cada hilo, <code>CucumberTestRunner</code> apunta qué navegador le toca.</li><li>Cucumber lee <code>checkout.feature</code> y prepara 4 escenarios.</li><li>Antes de cada escenario, el hook <code>@Before</code> abre un navegador limpio.</li><li>Cada frase llama a su método en <code>CheckoutSteps</code>, que usa las páginas.</li><li>Después, el hook <code>@After</code> hace una captura si algo falló y cierra el navegador.</li><li><code>BrowserAllureListener</code> añade CHROME o FIREFOX a cada resultado.</li><li>Los resultados quedan en <code>target/allure-results</code>. El informe se abre aparte con <code>mvn allure:serve</code>.</li></ol>',
'<p>Cucumber cuenta <b>58 pasos por navegador</b>: 50 son frases Gherkin y 8 son hooks, uno antes y uno después de cada escenario.</p>',
h2('pat','Patrones de diseño'),
'<p class="pu">Un patrón de diseño es una solución conocida a un problema que se repite. Estos son los que usa el proyecto:</p>',
table(['Patrón','Dónde','Qué problema resuelve'],[
['Page Object Model','pages/','Que los botones de una pantalla estén en un solo sitio. Si cambian, se corrige una clase.'],
['Simple Factory','DriverFactory','Que un único sitio decida cómo se crea cada navegador. Es un método con un switch; no es el "Factory Method" clásico, que usa herencia.'],
['Un driver por hilo','DriverManager','Que Chrome y Firefox no se mezclen al correr a la vez. Usa ThreadLocal.'],
['Interfaz fluida','LoginPage y las demás páginas','Que el código se lea como el recorrido del usuario: cada método devuelve la página siguiente.'],
['Clase base','BasePage','No repetir las esperas y los clics en cada página.'],
['Observer (listener)','BrowserAllureListener','Añadir el navegador al informe sin tocar las pruebas: Allure avisa y la clase reacciona.'],
],w=[22,26,52]),
h1(5,'Mapa de archivos'),
'<pre class="tree">'+e('''Final Task Java
├── pom.xml                          librerías y plugins
├── testng.xml                       Chrome y Firefox a la vez
├── README.md                        instrucciones de uso
├── .gitignore                       lo que Git no guarda
├── .vscode/launch.json              botones para VS Code y Cursor
├── docs/                            este documento y su fuente
└── src/test
    ├── java/com/epam/saucedemo
    │   ├── config/Config.java       lee los ajustes
    │   ├── driver/                  Browser, DriverFactory, DriverManager
    │   ├── pages/                   BasePage y 6 pantallas
    │   ├── steps/CheckoutSteps.java frases Gherkin y asserts
    │   ├── hooks/Hooks.java         antes y después de cada escenario
    │   ├── reporting/               listener de Allure
    │   └── runners/                 CucumberTestRunner
    └── resources
        ├── features/checkout.feature   las pruebas en frases
        ├── config.properties           ajustes que se pueden cambiar
        ├── log4j2.xml                  forma del log
        ├── categories.json             tipos de fallo en Allure
        ├── allure.properties           carpeta de resultados
        └── META-INF/services/          registro del listener''')+'</pre>',
'<p>Son <b>26 archivos de código</b>: 15 clases Java, 6 recursos y 5 en la raíz. La carpeta <code>docs/</code> guarda este PDF y el script que lo genera. Al ejecutar, Maven crea además <code>target/</code> (clases, logs, resultados e informe) y <code>.allure/</code> (la herramienta descargada). Esas dos no se editan ni se entregan.</p>',
h1(6,'Archivo por archivo'),
'<p>Cada apartado muestra el archivo completo, copiado del proyecto, y debajo una tabla que explica sus líneas. Las líneas sin explicación son imports, llaves, comentarios o código que se entiende solo. Los comentarios del código (en inglés, tras // o entre /** */) explican en una línea qué hace cada parte. Algunos archivos terminan con un <b>Dilo así</b>: una frase corta para explicarlo en voz alta.</p>']
k=0
for let,title,fs in FILES:
    B.append(h2('g'+let,f'{let}. {title}'))
    for p,l,pu,ex,no in fs:
        k+=1; name=p.split('/')[-1]; iid=f'f{k}'; TOC.append((3,iid,name))
        B.append(f'<section class="file"><h3 id="{iid}">{name}</h3><p class="path">{p}</p><p class="pu">{pu}</p>{code(p,l)}'+table(['Líneas','Qué hace'],[[rng(p,a,b),t] for a,b,t in ex],'ex keep' if len(ex)<7 else 'ex',[11,89])+(f'<p class="note">{no}</p>' if no else '')+'</section>')
TOC.append((3,'freadme','README.md'))
B.append('<section class="file"><h3 id="freadme">README.md</h3><p class="path">README.md</p><p class="pu">Las instrucciones de uso que pide la tarea. Está en inglés, como la tarea. Tiene estas partes:</p>'+table(['Parte','Qué cuenta'],[['Scenarios','Qué hacen UC-1 y UC-2'],['Prerequisites','Qué hay que tener instalado: JDK 17, Maven 3.9, Chrome y Firefox'],['Running the tests','Los comandos: con ventanas, sin ventanas y por etiqueta; también VS Code y Cursor'],['Configuration','Los ajustes de config.properties y sus valores'],['Allure report','Cómo abrir el informe y qué significa cada tipo de fallo'],['Project structure','El árbol de carpetas']],w=[28,72])+'</section>')
B+=[h1(7,'Todos los locators'),
'<p>Hay 23 locators y todos usan el atributo <b>data-test</b>. Es una etiqueta que los programadores de la web ponen a propósito para las pruebas. Es más segura que las clases CSS de diseño, que cambian cuando alguien cambia los colores o la forma.</p>',
'<p>De los 6 XPath, dos son imprescindibles porque buscan por el texto que se ve: la tarjeta de un producto por su nombre (PRODUCT_CARD) y el título del carrito. Los otros 4 también podrían ser CSS; están en XPath porque la tarea pide usar los dos tipos.</p>']
loc=[]
for f in ['BasePage','LoginPage','InventoryPage','CartPage','CheckoutInformationPage','CheckoutOverviewPage','CheckoutCompletePage']:
    s=open(f'src/test/java/com/epam/saucedemo/pages/{f}.java').read()
    for m in re.finditer(r'(?:By (\w+) = By\.(cssSelector|xpath)\("(.*)"\)|String (PRODUCT_CARD) =\s*"(.*)");',s):
        loc.append([f,m[1] or m[4],'CSS' if m[2]=='cssSelector' else 'XPath',c(m[3] or m[5])])
assert len(loc)==23 and sum(x[2]=='CSS' for x in loc)==17,len(loc)
B+=[table(['Página','Nombre','Tipo','Locator'],loc,'loc',[25,22,8,45]),
h1(8,'Todas las comprobaciones'),
'<p>Hay <b>7 asserts</b> distintos en CheckoutSteps. Cada uno lleva un mensaje que explica qué falló. En cada prueba de UC-1 se hacen 6 comprobaciones, y en cada una de UC-2, 9, porque algunas se repiten por cada producto.</p>',
table(['Qué se comprueba','Frase que lo hace','UC-1','UC-2'],[['Tras el login se ve "Products"','Given the user is logged in','1','1'],['El número del carrito es correcto','When the user adds','1','2'],['El producto está en el carrito','Then the cart should contain','1','2'],['Hay justo los productos añadidos','Then the cart should contain N items','1','1'],['Item total = suma de precios','Then the item total','1','1'],['Total = Item total + impuesto','Then the total','0','1'],['Sale "Thank you for your order!"','Then the confirmation message','1','1']],w=[38,38,12,12]),
'<p class="note"><b>Sobre "el precio final es igual a la suma".</b> La página muestra tres importes: Item total (suma de productos), Tax (impuesto) y Total. El <b>Total</b> lleva impuesto, así que nunca puede ser igual a la suma. Por eso se compara <b>Item total</b> con la suma y, aparte, se comprueba que Total = Item total + Tax. Ejemplo real: 29.99 + 9.99 = 39.98; impuesto 3.20; total 43.18.</p>',
h2('err','Qué pasa cuando algo sale mal'),
table(['Si pasa esto…','…el proyecto hace esto'],[['Un elemento no aparece','Espera hasta 10 s; luego falla y dice qué elemento buscaba'],['La web rechaza el login','Falla con "Login rejected: " y el mensaje que muestra la web'],['La web rechaza el formulario','Falla con "Checkout form rejected: " y el mensaje de la web'],['Se pide un navegador que no existe','El error dice qué navegadores valen'],['Falta un ajuste en la configuración','El error dice qué ajuste falta'],['La web no carga en 30 s','La pide una vez más. Si vuelve a fallar, la prueba falla y Allure la pone en "Site unreachable or too slow to load"'],['Ninguna prueba coincide con la etiqueta','Todo falla, en vez de salir en verde sin probar nada'],['Falla un escenario','Se adjunta una captura y el navegador se cierra igual'],['Falla la propia captura','Se apunta un aviso en el log, sin tapar el error original']],w=[36,64]),
h1(9,'Cómo ejecutar y ver el informe'),
table(['Comando','Qué hace'],[[c('mvn clean test'),'Los dos navegadores, con ventanas'],[c('mvn clean test -Dheadless=true'),'Lo mismo, sin ventanas'],[c('mvn clean test -Dcucumber.filter.tags="@UC-2"'),'Solo UC-2'],[c('mvn allure:serve'),'Crea el informe y lo abre en el navegador'],[c('mvn allure:report'),'Crea el informe en target/site/allure-maven-plugin']],w=[52,48]),
'<p class="sm">Usa siempre <code>clean</code> antes de entregar: sin él, los resultados de ejecuciones anteriores se suman al informe.</p>',
'<figure><img src="img/overview.png"><figcaption>Resumen de Allure: 8 tests, 100 %, cuatro en cada navegador.</figcaption></figure>',
'<figure><img src="img/test.png"><figcaption>UC-2 en Chrome: los datos usados y cada paso Gherkin con su tiempo.</figcaption></figure>',
'<p>Una prueba que nunca falla no demuestra nada. Por eso se hizo una copia del proyecto con dos errores a propósito: un mensaje esperado incorrecto y un producto que no existe. El proyecto real no se tocó.</p>',
'<figure><img src="img/failed.png"><figcaption>Fallo provocado en Firefox: dice qué se esperaba, qué se encontró y en qué paso.</figcaption></figure>',
'<figure><img src="img/categories.png"><figcaption>Los fallos provocados, ordenados por tipo: 2 de comprobación y 2 de elemento no encontrado.</figcaption></figure>',
h2('log','Trozo real del log'),
'<div class="code">'+''.join(f'<div class="l"><span class="n">{i}</span><span class="t">{e(x.rstrip())}</span></div>' for i,x in enumerate(open(D+'/run.log').read().split('\n')[:14],1))+'</div>',
'<p>Las líneas de Chrome y Firefox salen mezcladas porque corren a la vez. La etiqueta [CHROME] o [FIREFOX] permite separarlas.</p>',
h1(10,'Criterios de evaluación'),
table(['Criterio','Máx.','Qué se hizo, en simple','Dónde verlo'],[
['Test Automation tool','20','Selenium 4. Los drivers se descargan solos. Ventana de tamaño fijo, 30 s máximo de carga, modo sin ventanas y el navegador siempre se cierra','DriverFactory, DriverManager, Hooks'],
['Browsers','15','Chrome y Firefox a la vez, cada uno en su hilo y sin mezclarse','testng.xml, DriverManager'],
['Locators','20','23 locators privados con data-test: 17 CSS y 6 XPath','pages/, sección 7'],
['Test Automation Approach','10','BDD con Cucumber: Given, When, Then, Background y Scenario Outline','checkout.feature, CheckoutSteps'],
['Assertions','15','7 asserts con mensaje, errores claros y capturas','CheckoutSteps, sección 8'],
['Overall Quality','20','Capas separadas, sin código repetido, README y este documento','Todo el proyecto'],
['Bonus: Patterns','6','POM, Simple Factory, ThreadLocal, interfaz fluida y Observer','Sección 4'],
['Bonus: Loggers','4','Log4j2 en consola y en archivo, con el navegador en cada línea','log4j2.xml']],w=[21,8,43,28]),
h1(11,'Preguntas que te pueden hacer')]
QA=[('¿Qué hace tu proyecto, en pocas palabras?','Prueba la compra completa en saucedemo.com, con uno y con dos productos, en Chrome y Firefox a la vez. Al final deja un informe en Allure y un log.'),
('¿Por qué TestNG y no JUnit?','Porque con TestNG, correr las mismas pruebas en dos navegadores a la vez es tan fácil como poner dos bloques en testng.xml.'),
('¿Cómo evitas que los navegadores se mezclen?','Con ThreadLocal: cada hilo guarda su propio navegador, como una taquilla personal. Además, cada escenario abre un navegador nuevo.'),
('¿Por qué no usas Thread.sleep?','Thread.sleep espera siempre el tiempo completo, aunque la página ya esté lista. La espera explícita sigue en cuanto aparece el elemento. Tampoco uso esperas implícitas, porque mezclarlas da tiempos raros.'),
('¿Por qué BigDecimal para los precios?','Porque double no guarda bien algunos decimales: 7.99 + 49.99 da 57.980000000000004 en vez de 57.98. Con dinero, BigDecimal es exacto.'),
('¿Por qué los asserts no están en las páginas?','La página solo dice lo que hay en pantalla. Quien decide si está bien es la prueba. Así la misma página sirve para otras pruebas.'),
('¿Cuándo usas XPath y cuándo CSS?','CSS por defecto, porque es más corto. XPath cuando hay que buscar por el texto visible, como la tarjeta de un producto por su nombre. Otros 4 XPath podrían ser CSS; están así porque la tarea pide los dos tipos.'),
('¿Qué pasa si cambia un botón en la web?','Cambio el locator en una sola página. Las frases y los steps no se tocan.'),
('¿Cómo añadirías Edge?','Un valor más en el enum Browser, un caso con sus opciones en DriverFactory y un bloque más en testng.xml.'),
('¿Cómo probarías otro producto?','Añado una fila en la tabla Examples del .feature. No hace falta escribir código.'),
('¿Qué diferencia hay entre failed y broken en Allure?','failed: una comprobación no se cumplió, la web hizo algo distinto. broken: la prueba no pudo terminar, por ejemplo porque no apareció un elemento.'),
('¿Qué pasa si escribo mal una etiqueta?','Falla toda la ejecución, porque failIfNoTests está activado. Sin eso, se ejecutarían 0 pruebas y saldría en verde.'),
('¿Usas reintentos?','Solo uno, al abrir la web, si la página no carga en 30 s: eso depende de la red, no de la tienda. Las pruebas completas no se repiten, porque eso escondería fallos de verdad.'),
('¿Qué es el glue?','La lista de paquetes donde Cucumber busca los steps y los hooks, es decir, el código que "pega" las frases con Java.'),
('¿Para qué sirve el listener de Allure?','Para que el informe distinga Chrome de Firefox. Sin él, Allure pensaría que es la misma prueba repetida y mostraría 4 en vez de 8.'),
('¿No es un riesgo la contraseña en un archivo?','Aquí no: es una contraseña pública de demostración que la propia web muestra. En un proyecto real iría en una variable de entorno o un gestor de secretos y se pasaría con -Dpassword.'),
('¿DriverFactory es un Factory Method?','No, es una Simple Factory: un método con un switch. El Factory Method clásico usa subclases para crear objetos, y con dos navegadores no hacía falta.')]
B+=['<div class="qa"><p class="q">'+e(q)+'</p><p>'+e(a)+'</p></div>' for q,a in QA]
B+=[h1(12,'Lo que no se probó'),
'<ul><li>Solo se probó en Linux (Fedora), con Chrome 156 y Firefox 160 y 161. No se probó en Windows ni en macOS, aunque el código no tiene nada propio de un sistema.</li><li>Se ejecutó con Maven, VS Code, Cursor y el lanzador de TestNG de IntelliJ que trae Android Studio. Los tres últimos, el 23 de noviembre; después de los cambios del 24 se repitió con Maven, con y sin ventanas. No se abrió IntelliJ en sí.</li><li>Se ejecutó con Java 25. El código está compilado para Java 17 y ninguna librería pide más, pero no se probó con un Java 17 real.</li><li>El botón ▶ de pruebas de VS Code y Cursor no encuentra los escenarios. Por eso están los botones de <code>.vscode/launch.json</code>.</li><li>Las pruebas necesitan internet y que saucedemo.com funcione.</li><li>En UC-2 no se puede poner el mismo producto dos veces: la web solo deja añadirlo una vez.</li></ul>',
h1(13,'Otros términos'),
'<p class="sm pu">Las ideas principales están en la sección 2. Aquí van otras palabras que aparecen en el código.</p>',
table(['Término','Qué significa'],[['Background','Pasos que se hacen antes de cada escenario de la feature, como el login.'],['BigDecimal','Tipo de número de Java exacto con decimales. Se usa para el dinero.'],['Etiqueta (tag)','Marca como @UC-1 para ejecutar solo algunos escenarios.'],['Feature','Archivo .feature con los escenarios escritos en Gherkin.'],['Headless','Navegador sin ventana. Más rápido y útil en servidores.'],['Hook','Código que corre solo antes (@Before) o después (@After) de cada escenario.'],['Listener','Clase que reacciona cuando otra le avisa de algo.'],['Scenario Outline','Plantilla de escenario que se repite por cada fila de la tabla Examples.'],['Step definition','Método Java unido a una frase Gherkin.'],['ThreadLocal','Variable con un valor distinto en cada hilo, como una taquilla por hilo.']],w=[24,76])]
toc=''.join(f'<a class="t{l}" href="#{i}"><span>{t}</span><b>{PAGES.get(i,"")}</b></a>' for l,i,t in TOC)
CSS='''@page{size:A4;margin:18mm 17mm 18mm;@bottom-right{content:counter(page);font:8.5pt "Open Sans";color:#5b6770}@bottom-left{content:"SauceDemo E2E · Documentación técnica";font:8.5pt "Open Sans";color:#5b6770}}
@page:first{margin:0;@bottom-right{content:none}@bottom-left{content:none}}
*{box-sizing:border-box}body{margin:0;font:10pt/1.5 "Open Sans",sans-serif;color:#1c2a33;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.cover{height:297mm;width:210mm;background:#10302f;color:#f3f7f4;padding:60mm 24mm 24mm;display:flex;flex-direction:column;break-after:page}
.cover h1{all:unset;font:700 38pt/1.12 "Red Hat Display";max-width:150mm}.cover p{font-size:13pt;color:#b9d3cc;max-width:135mm;margin:8mm 0 0}.cover .f{margin-top:auto;font-size:10pt;color:#b9d3cc}.cover .bar{width:34mm;height:2.2mm;background:#3ddc91;margin-bottom:10mm}
.toc{break-after:page}.toc h1{break-before:auto}.toc a{display:flex;justify-content:space-between;color:inherit;text-decoration:none;border-bottom:.2mm dotted #c3cdd0}.toc{line-height:1.27}.toc .t1{font-weight:600;margin-top:1.1mm}.toc .t2{padding-left:6mm;font-size:9.4pt}.toc .t3{padding-left:13mm;font-size:8.6pt;color:#45545d;line-height:1.34}.toc b{font-weight:600}
h1{font:700 20pt/1.2 "Red Hat Display";color:#10302f;break-before:page;margin:0 0 5mm;padding-bottom:2.5mm;border-bottom:.7mm solid #1f9d6b}h1 span{color:#17784f;margin-right:4mm}
h2{font:700 14pt/1.25 "Red Hat Display";color:#10302f;margin:8mm 0 3mm;break-after:avoid}h3{font:700 12.5pt/1.2 "Red Hat Display";color:#17784f;margin:0;break-after:avoid}
p{margin:0 0 2.8mm;orphans:3;widows:3}.sm{font-size:9pt;color:#45545d}.path{font:8.4pt "Liberation Mono";color:#5b6770;margin:.6mm 0 2mm;break-after:avoid}
li{margin-bottom:1.3mm}code{font:8.7pt "Liberation Mono";background:#eaf1ee;padding:0 1mm;border-radius:.6mm;overflow-wrap:anywhere}
table{width:100%;border-collapse:collapse;margin:1mm 0 4mm;font-size:9pt;table-layout:fixed}th{background:#10302f;color:#f3f7f4;text-align:left;padding:1.6mm 2.2mm;font-weight:600}td{padding:1.5mm 2.2mm;border-bottom:.2mm solid #d3dcdd;vertical-align:top;overflow-wrap:anywhere}tr{break-inside:avoid}thead{display:table-header-group}
.ex td:first-child{font:8.4pt "Liberation Mono";color:#17784f;white-space:nowrap}.loc{font-size:7.9pt}.loc td{padding:1.1mm 2mm}.loc code{font-size:7.2pt}
.keep,.short{break-inside:avoid}.pu{break-after:avoid}.code .l:nth-child(-n+6){break-after:avoid}h1.flow{break-before:auto;break-after:avoid;margin-top:11mm}.file{margin:7mm 0 9mm}.code{border:.2mm solid #d3dcdd;background:#f6f9f8;border-radius:1mm;padding:1.5mm 0;margin:2mm 0 3mm;font:7.5pt/1.42 "Liberation Mono",monospace;-webkit-box-decoration-break:clone}
.l{display:flex;break-inside:avoid}.n{width:9mm;flex:none;text-align:right;padding-right:2.4mm;color:#8a979d}.t{white-space:pre-wrap;overflow-wrap:anywhere;flex:1;padding-right:2mm}
.code i{font-style:normal}.c{color:#6b7a80}.s{color:#9a4b12}.k{color:#13569b}.a{color:#7a3e9d}
.note{background:#fff6df;border:.2mm solid #ecd9a0;padding:2mm 3mm;font-size:9pt;border-radius:1mm;break-inside:avoid}
.kpis{display:flex;gap:3mm;margin:4mm 0}.kpis div{flex:1;background:#eaf1ee;padding:3mm;text-align:center;font-size:8.8pt;border-radius:1mm}.kpis b{display:block;font:700 17pt "Red Hat Display";color:#17784f}
.layers{margin:3mm 0}.layers div{display:flex;gap:4mm;background:#eaf1ee;border:.2mm solid #bcd3ca;padding:2.6mm 4mm;margin-bottom:1.4mm}.layers b{width:34mm;color:#10302f}
.tree{font:8.2pt/1.5 "Liberation Mono";background:#f6f9f8;border:.2mm solid #d3dcdd;padding:3mm 4mm;margin:0 0 4mm}
figure{margin:3mm 0 5mm;break-inside:avoid}figure img{display:block;margin:0 auto;width:80%;border:.2mm solid #c3cdd0}figcaption{text-align:center;font-size:8.8pt;color:#45545d;margin-top:1mm}
.qa{break-inside:avoid;margin-bottom:3.6mm}.qa p{margin:0}.q{font-weight:700;color:#10302f}.ej{color:#45545d;font-style:italic;font-size:9pt}'''
doc=f'<!doctype html><html lang="es"><head><meta charset="utf-8"><title>SauceDemo E2E: documentación técnica</title><style>{CSS}</style></head><body><div class="cover"><div class="bar"></div><h1>SauceDemo E2E Documentación técnica</h1><p>Explicación detallada de cada archivo del proyecto de pruebas automáticas con Java, Selenium, Cucumber, TestNG y Allure.</p><div class="f">Final Task · Automated Testing with Java · EPAM<br>Describe el código del {HOY.day} de {MES[HOY.month-1]} de {HOY.year}</div></div><div class="toc"><h1 style="break-before:auto">Índice</h1>{toc}</div>{"".join(B)}</body></html>'
open(D+'/doc.html','w').write(doc); json.dump(TOC,open(D+'/toc.json','w'))
