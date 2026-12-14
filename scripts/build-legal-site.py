# Genera las páginas legales públicas (index, privacidad y terminos; es/en/pt en cada una) para GitHub Pages.
# Uso:  CONTACT_EMAIL=tu@correo.com python scripts/build-legal-site.py [carpeta_de_salida]
#       python scripts/build-legal-site.py --preview     (correo de ejemplo, solo para verlas en local)
# Salida por defecto: site-build/ (ignorada por git; el workflow .github/workflows/pages.yml la publica).
# El correo de contacto NO vive en el repo: sale de la variable de repositorio CONTACT_EMAIL (Settings →
# Secrets and variables → Actions → Variables). Sin él, el script falla a propósito.
import html, os, pathlib, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
_args = [a for a in sys.argv[1:] if not a.startswith('--')]
PREVIEW = '--preview' in sys.argv
EMAIL = os.environ.get('CONTACT_EMAIL', '').strip() or ('correo-por-definir@example.com' if PREVIEW else '')
if not EMAIL:
    sys.exit('Falta CONTACT_EMAIL (el correo de contacto que se publica en las páginas). Usa --preview para probar en local.')
OUT = pathlib.Path(_args[0]) if _args else ROOT / 'site-build'
OUT.mkdir(parents=True, exist_ok=True)
shutil.copyfile(ROOT / 'assets' / 'favicon.png', OUT / 'favicon.png')
# Logo del correo de inicio de sesión (lo referencia la plantilla de Supabase).
shutil.copyfile(ROOT / 'assets' / 'email-logo.png', OUT / 'email-logo.png')
UPDATED = {'es': 'Última actualización: 12 de diciembre de 2026', 'en': 'Last updated: December 12, 2026', 'pt': 'Última atualização: 12 de dezembro de 2026'}
LANG_NAMES = {'es': 'Español', 'en': 'English', 'pt': 'Português'}
CONTACT = {'es': 'Contacto', 'en': 'Contact', 'pt': 'Contato'}
CONTACT_TEXT = {
    'es': f'Escríbenos a <a href="mailto:{EMAIL}">{EMAIL}</a> para cualquier duda o solicitud sobre tus datos o esta página.',
    'en': f'Write to <a href="mailto:{EMAIL}">{EMAIL}</a> with any question or request about your data or this page.',
    'pt': f'Escreva para <a href="mailto:{EMAIL}">{EMAIL}</a> para qualquer dúvida ou pedido sobre seus dados ou esta página.',
}
BACK = {'es': 'Inicio', 'en': 'Home', 'pt': 'Início'}

PRIVACY = {
'es': ('Política de privacidad de Clara', [
 ('Qué datos maneja Clara', [
  '<b>Tus datos financieros</b> (gastos, categorías, metas, retos, ajustes) se guardan <b>en tu dispositivo</b>. Clara funciona completa sin cuenta y sin conexión.',
  '<b>Respaldo en la nube (opcional y gratuito, con o sin Clara Plus):</b> solo si creas una cuenta y activas el respaldo, Clara sube <b>una copia</b> de tus datos (el mismo contenido del respaldo manual) a un servidor de <b>Supabase</b>, protegida con tu cuenta: solo tú puedes leerla (seguridad a nivel de fila) y viaja y se guarda cifrada en tránsito y en reposo. Nada se sube mientras el respaldo esté apagado. Puedes recuperarla en otro teléfono.',
  '<b>Cuenta (opcional):</b> tu correo electrónico, usado solo para iniciar sesión (con un código que te enviamos, con Google o con Apple) y para identificar tu respaldo. Si entras con Google o Apple, esos servicios nos confirman tu identidad y tu correo; no recibimos tu contraseña. Puedes eliminar tu cuenta desde la app (Cuenta y respaldo → Eliminar mi cuenta): se borran tu cuenta y tu copia en la nube. Tus datos en el teléfono no se tocan.',
  '<b>Respaldo manual:</b> si exportas un respaldo, tú decides dónde guardarlo (notas, correo, nube).',
  '<b>Métricas de uso:</b> Clara cuenta eventos anónimos (por ejemplo, «se abrió la app», «se vio la pantalla de Plus») para mejorar el producto; una parte se envía a <b>Google Analytics para Firebase</b>. Nunca incluyen montos, comercios, notas, tu nombre ni tu correo. En la UE y el Reino Unido solo se recopilan con tu consentimiento.']),
 ('Servicios de terceros', [
  '<b>Google AdMob</b> muestra anuncios en el plan gratuito y puede usar el identificador de publicidad de tu dispositivo. En la UE y el Reino Unido se te pide consentimiento antes de mostrar anuncios; puedes cambiarlo en Ajustes → Privacidad → Preferencias de anuncios. Con Clara Plus no se muestran anuncios.',
  '<b>RevenueCat</b> gestiona las suscripciones junto con Google Play y App Store. Recibe un identificador de compra (anónimo o el identificador de tu cuenta) y el estado de tu suscripción; no recibe tus datos financieros. El pago lo procesa la tienda; Clara no ve tu tarjeta.',
  '<b>Supabase</b> aloja la cuenta y el respaldo en la nube (solo si los usas).',
  '<b>Google Sign-In y Sign in with Apple</b> permiten iniciar sesión (solo si eliges esos métodos).',
  '<b>open.er-api.com y Frankfurter API</b> proveen tasas de cambio. Solo se consulta una lista de tasas; no se envía información personal.']),
 ('Suscripción', [
  'Clara Plus es una suscripción que se renueva sola al final de cada periodo y se cobra a tu cuenta de la tienda. Puedes cancelarla cuando quieras en los ajustes de suscripciones de Google Play o App Store; mantienes Plus hasta el final del periodo pagado. Eliminar tu cuenta de Clara <b>no cancela</b> la suscripción: se cancela en la tienda.']),
 ('Tus derechos', [
  'Puedes borrar todos tus datos del teléfono con «Reiniciar datos» en Ajustes o desinstalando la app.',
  'Puedes eliminar tu cuenta y tu copia en la nube desde la app.',
  'Clara no recopila datos de menores a sabiendas.']),
 ('Cambios a esta política', [
  'Si cambiamos algo importante lo reflejaremos aquí y actualizaremos la fecha de arriba.']),
]),
'en': ('Clara Privacy Policy', [
 ('What data Clara handles', [
  '<b>Your financial data</b> (expenses, categories, goals, challenges, settings) is stored <b>on your device</b>. Clara works fully without an account and offline.',
  '<b>Cloud backup (optional and free, with or without Clara Plus):</b> only if you create an account and turn backup on, Clara uploads <b>one copy</b> of your data (the same content as the manual backup) to a <b>Supabase</b> server, protected by your account: only you can read it (row-level security) and it is encrypted in transit and at rest. Nothing is uploaded while backup is off. You can restore it on another phone.',
  '<b>Account (optional):</b> your email address, used only to sign in (with a code we send you, with Google or with Apple) and to identify your backup. If you sign in with Google or Apple, those services confirm your identity and email to us; we never receive your password. You can delete your account from the app (Account and backup → Delete my account): your account and your cloud copy are erased. Data on your phone is not touched.',
  '<b>Manual backup:</b> if you export a backup, you decide where to keep it (notes, email, cloud).',
  '<b>Usage metrics:</b> Clara counts anonymous events (for example, “the app was opened”, “the Plus screen was viewed”) to improve the product; some are sent to <b>Google Analytics for Firebase</b>. They never include amounts, merchants, notes, your name or your email. In the EU and UK they are only collected with your consent.']),
 ('Third-party services', [
  '<b>Google AdMob</b> shows ads on the free plan and may use your device’s advertising identifier. In the EU and UK you are asked for consent before ads are shown; you can change it in Settings → Privacy → Ad preferences. With Clara Plus no ads are shown.',
  '<b>RevenueCat</b> manages subscriptions together with Google Play and the App Store. It receives a purchase identifier (anonymous or your account identifier) and your subscription status; it does not receive your financial data. The store processes payment; Clara never sees your card.',
  '<b>Supabase</b> hosts the account and the cloud backup (only if you use them).',
  '<b>Google Sign-In and Sign in with Apple</b> let you sign in (only if you choose those methods).',
  '<b>open.er-api.com and Frankfurter API</b> provide exchange rates. Only a list of rates is requested; no personal information is sent.']),
 ('Subscription', [
  'Clara Plus is a subscription that renews automatically at the end of each period and is charged to your store account. You can cancel any time in the subscription settings of Google Play or the App Store; you keep Plus until the end of the paid period. Deleting your Clara account <b>does not cancel</b> the subscription: cancel it in the store.']),
 ('Your rights', [
  'You can erase all your data from the phone with “Reset data” in Settings or by uninstalling the app.',
  'You can delete your account and your cloud copy from the app.',
  'Clara does not knowingly collect data from children.']),
 ('Changes to this policy', [
  'If we change something important we will reflect it here and update the date above.']),
]),
'pt': ('Política de privacidade da Clara', [
 ('Que dados a Clara trata', [
  '<b>Seus dados financeiros</b> (gastos, categorias, metas, desafios, ajustes) ficam <b>no seu dispositivo</b>. A Clara funciona completa sem conta e sem internet.',
  '<b>Backup na nuvem (opcional e gratuito, com ou sem Clara Plus):</b> somente se você criar uma conta e ativar o backup, a Clara envia <b>uma cópia</b> dos seus dados (o mesmo conteúdo do backup manual) para um servidor do <b>Supabase</b>, protegida pela sua conta: só você pode lê-la (segurança em nível de linha) e ela é criptografada em trânsito e em repouso. Nada é enviado enquanto o backup estiver desligado. Você pode recuperá-la em outro celular.',
  '<b>Conta (opcional):</b> seu e-mail, usado só para entrar (com um código que enviamos, com Google ou com Apple) e para identificar seu backup. Se você entrar com Google ou Apple, esses serviços nos confirmam sua identidade e seu e-mail; não recebemos sua senha. Você pode excluir sua conta no app (Conta e backup → Excluir minha conta): sua conta e sua cópia na nuvem são apagadas. Os dados do celular não são tocados.',
  '<b>Backup manual:</b> se você exportar um backup, você decide onde guardá-lo (notas, e-mail, nuvem).',
  '<b>Métricas de uso:</b> a Clara conta eventos anônimos (por exemplo, “o app foi aberto”, “a tela do Plus foi vista”) para melhorar o produto; parte é enviada ao <b>Google Analytics para Firebase</b>. Nunca incluem valores, estabelecimentos, notas, seu nome nem seu e-mail. Na UE e no Reino Unido só são coletadas com o seu consentimento.']),
 ('Serviços de terceiros', [
  '<b>Google AdMob</b> mostra anúncios no plano gratuito e pode usar o identificador de publicidade do seu dispositivo. Na UE e no Reino Unido pedimos seu consentimento antes de exibir anúncios; você pode mudá-lo em Ajustes → Privacidade → Preferências de anúncios. Com a Clara Plus não há anúncios.',
  '<b>RevenueCat</b> gerencia as assinaturas junto com o Google Play e a App Store. Recebe um identificador de compra (anônimo ou o da sua conta) e o estado da assinatura; não recebe seus dados financeiros. O pagamento é processado pela loja; a Clara não vê seu cartão.',
  '<b>Supabase</b> hospeda a conta e o backup na nuvem (somente se você os usar).',
  '<b>Google Sign-In e Sign in with Apple</b> permitem entrar (somente se você escolher esses métodos).',
  '<b>open.er-api.com e Frankfurter API</b> fornecem taxas de câmbio. Só se consulta uma lista de taxas; nenhuma informação pessoal é enviada.']),
 ('Assinatura', [
  'A Clara Plus é uma assinatura que se renova sozinha ao fim de cada período e é cobrada na sua conta da loja. Você pode cancelá-la quando quiser nos ajustes de assinaturas do Google Play ou da App Store; você mantém o Plus até o fim do período pago. Excluir sua conta da Clara <b>não cancela</b> a assinatura: ela se cancela na loja.']),
 ('Seus direitos', [
  'Você pode apagar todos os seus dados do celular com “Reiniciar dados” em Ajustes ou desinstalando o app.',
  'Você pode excluir sua conta e sua cópia na nuvem pelo app.',
  'A Clara não coleta dados de menores de forma consciente.']),
 ('Mudanças nesta política', [
  'Se mudarmos algo importante, refletiremos aqui e atualizaremos a data acima.']),
]),
}

TERMS = {
'es': ('Términos de uso de Clara', [
 ('Qué es Clara', [
  'Clara es una app de finanzas personales con enfoque en hábitos. Te ayuda a registrar gastos, planear tu presupuesto, ahorrar y ver tu progreso. Al usarla aceptas estos términos; si no estás de acuerdo, no la uses.']),
 ('Clara no es asesoría financiera', [
  'La información, los cálculos, los avisos y los retos de Clara son orientativos y de uso personal. No constituyen asesoría financiera, legal, contable ni de inversión. Las decisiones sobre tu dinero son tuyas y las tomas bajo tu responsabilidad. Las tasas de cambio provienen de terceros y pueden diferir de las de tu banco o casa de cambio.']),
 ('Tus datos y tu cuenta', [
  'Tus datos viven en tu dispositivo. Tú eres responsable de conservar respaldos si no activas el respaldo en la nube. La cuenta es opcional y solo sirve para el respaldo; mantén seguro tu acceso. Cómo tratamos tus datos está explicado en la <a href="privacidad.html">Política de privacidad</a>.']),
 ('Clara Plus y suscripciones', [
  'Clara es gratuita con anuncios. Clara Plus es una suscripción opcional (mensual o anual) que quita los anuncios y deja abiertos los extras. El precio y la eventual prueba gratuita se muestran en la tienda antes de comprar. El cobro, la renovación automática y los reembolsos los gestiona Google Play o la App Store según sus políticas; se renueva al final de cada periodo salvo que canceles al menos 24 horas antes, desde los ajustes de suscripciones de la tienda. Eliminar tu cuenta de Clara no cancela la suscripción. Los anuncios con recompensa son opcionales y su recompensa (por ejemplo, una prueba breve de Plus) se otorga una vez por periodo.']),
 ('Uso aceptable', [
  'No uses Clara para actividades ilegales, ni intentes vulnerar su seguridad, el servicio de respaldo o las cuentas de otras personas, ni la copies o revendas. Podemos suspender el acceso a la cuenta en la nube si se hace un uso abusivo.']),
 ('Disponibilidad y cambios', [
  'Trabajamos para que Clara funcione bien, pero se ofrece «tal cual», sin garantía de que esté libre de errores o disponible siempre. Podemos modificar o retirar funciones, y actualizar estos términos; si el cambio es importante lo avisaremos en la app o en esta página y se actualizará la fecha.']),
 ('Propiedad intelectual', [
  'Clara, su nombre, su logotipo, su diseño y su código pertenecen a sus creadores. Tus datos siguen siendo tuyos.']),
 ('Límite de responsabilidad', [
  'En la medida que permita la ley, Clara y sus creadores no responden por pérdidas indirectas ni por decisiones tomadas con base en la información de la app, ni por la pérdida de datos cuando no exista un respaldo. Nada de esto limita los derechos que la ley te reconozca como consumidor.']),
]),
'en': ('Clara Terms of Use', [
 ('What Clara is', [
  'Clara is a personal-finance app focused on habits. It helps you log expenses, plan your budget, save and see your progress. By using it you accept these terms; if you disagree, please do not use it.']),
 ('Clara is not financial advice', [
  'Clara’s information, calculations, notices and challenges are guidance for personal use. They are not financial, legal, accounting or investment advice. Decisions about your money are yours and made at your own responsibility. Exchange rates come from third parties and may differ from your bank’s or exchange house’s.']),
 ('Your data and your account', [
  'Your data lives on your device. You are responsible for keeping backups if you do not turn on cloud backup. The account is optional and only serves the backup; keep your access safe. How we handle your data is explained in the <a href="privacidad.html">Privacy Policy</a>.']),
 ('Clara Plus and subscriptions', [
  'Clara is free with ads. Clara Plus is an optional subscription (monthly or yearly) that removes ads and keeps extras unlocked. The price and any free trial are shown in the store before you buy. Billing, automatic renewal and refunds are handled by Google Play or the App Store under their policies; it renews at the end of each period unless you cancel at least 24 hours before, from the store’s subscription settings. Deleting your Clara account does not cancel the subscription. Rewarded ads are optional and their reward (for example, a short Plus trial) is granted once per period.']),
 ('Acceptable use', [
  'Do not use Clara for illegal activities, try to breach its security, the backup service or other people’s accounts, or copy or resell it. We may suspend access to the cloud account in case of abusive use.']),
 ('Availability and changes', [
  'We work to make Clara run well, but it is provided “as is”, with no guarantee that it is error-free or always available. We may modify or remove features and update these terms; if the change is important we will say so in the app or on this page and update the date.']),
 ('Intellectual property', [
  'Clara, its name, logo, design and code belong to its creators. Your data remains yours.']),
 ('Limitation of liability', [
  'To the extent permitted by law, Clara and its creators are not liable for indirect losses, for decisions made based on the app’s information, or for data loss when no backup exists. Nothing here limits the rights the law gives you as a consumer.']),
]),
'pt': ('Termos de uso da Clara', [
 ('O que é a Clara', [
  'A Clara é um app de finanças pessoais focado em hábitos. Ajuda você a registrar gastos, planejar seu orçamento, economizar e ver seu progresso. Ao usá-lo você aceita estes termos; se não concordar, não o use.']),
 ('A Clara não é assessoria financeira', [
  'As informações, os cálculos, os avisos e os desafios da Clara são orientativos e de uso pessoal. Não constituem assessoria financeira, jurídica, contábil nem de investimentos. As decisões sobre seu dinheiro são suas e tomadas sob sua responsabilidade. As taxas de câmbio vêm de terceiros e podem diferir das do seu banco ou casa de câmbio.']),
 ('Seus dados e sua conta', [
  'Seus dados ficam no seu dispositivo. Você é responsável por manter backups se não ativar o backup na nuvem. A conta é opcional e serve apenas para o backup; mantenha seu acesso seguro. Como tratamos seus dados está explicado na <a href="privacidad.html">Política de privacidade</a>.']),
 ('Clara Plus e assinaturas', [
  'A Clara é gratuita com anúncios. A Clara Plus é uma assinatura opcional (mensal ou anual) que remove os anúncios e mantém os extras liberados. O preço e o eventual período de teste aparecem na loja antes da compra. Cobrança, renovação automática e reembolsos são geridos pelo Google Play ou pela App Store conforme suas políticas; renova-se ao fim de cada período, a menos que você cancele ao menos 24 horas antes, nos ajustes de assinaturas da loja. Excluir sua conta da Clara não cancela a assinatura. Os anúncios com recompensa são opcionais e sua recompensa (por exemplo, um teste curto do Plus) é concedida uma vez por período.']),
 ('Uso aceitável', [
  'Não use a Clara para atividades ilegais, nem tente violar sua segurança, o serviço de backup ou as contas de outras pessoas, nem a copie ou revenda. Podemos suspender o acesso à conta na nuvem em caso de uso abusivo.']),
 ('Disponibilidade e mudanças', [
  'Trabalhamos para que a Clara funcione bem, mas ela é oferecida “como está”, sem garantia de que esteja livre de erros ou sempre disponível. Podemos modificar ou retirar funções e atualizar estes termos; se a mudança for importante, avisaremos no app ou nesta página e atualizaremos a data.']),
 ('Propriedade intelectual', [
  'A Clara, seu nome, logotipo, design e código pertencem a seus criadores. Seus dados continuam sendo seus.']),
 ('Limite de responsabilidade', [
  'Na medida permitida por lei, a Clara e seus criadores não respondem por perdas indiretas, por decisões tomadas com base nas informações do app, nem pela perda de dados quando não houver backup. Nada disso limita os direitos que a lei lhe reconhece como consumidor.']),
]),
}

LANGS = ['es', 'en', 'pt']
CSS = """:root{--ink:#0E1822;--muted:#3F5160;--sky:#38BDF8;--sky-soft:#BFE8FD;--bg:#F4F8FB;--card:#fff;--line:#D5E4EE}
@media (prefers-color-scheme:dark){:root{--ink:#F1F6FA;--muted:#B6C6D2;--bg:#0B141C;--card:#111E29;--line:#223545;--sky-soft:#0B3A57}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.65 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
.wrap{max-width:760px;margin:0 auto;padding:28px 20px 64px}
header{display:flex;align-items:center;gap:12px;flex-wrap:wrap;justify-content:space-between;margin-bottom:24px}
.brand{display:flex;align-items:center;gap:10px;color:var(--ink);text-decoration:none;font-weight:800;font-size:20px}
.brand svg{width:34px;height:34px}
.langs{display:flex;gap:6px}.langs button{font:inherit;font-size:14px;padding:6px 12px;border-radius:999px;border:1px solid var(--line);background:var(--card);color:var(--ink);cursor:pointer}
.langs button[aria-pressed=true]{background:var(--ink);color:var(--bg);border-color:var(--ink)}
h1{font-size:32px;line-height:1.2;margin:8px 0 4px}h2{font-size:20px;margin:32px 0 8px}
.updated{color:var(--muted);font-size:14px;margin:0 0 8px}
p,li{color:var(--ink)}a{color:#0369A1}@media (prefers-color-scheme:dark){a{color:var(--sky)}}
.card{display:block;background:var(--card);border:1px solid var(--line);border-radius:16px;padding:18px 20px;margin:12px 0;text-decoration:none;color:var(--ink)}
.card strong{display:block;font-size:18px}.card span{color:var(--muted);font-size:15px}
.lead{background:var(--sky-soft);border-radius:16px;padding:18px 20px;margin:16px 0}
footer{margin-top:40px;color:var(--muted);font-size:14px}
:target{scroll-margin-top:16px}
"""
LOGO = '<svg viewBox="0 0 100 100" aria-hidden="true"><path d="M73.04 72.74 A31 31 0 1 1 73.04 31.26" fill="none" stroke="var(--ink)" stroke-width="9" stroke-linecap="round"/><g transform="translate(52 52) scale(.6) translate(-51 -54.75)"><path d="M50 80 L50 62" stroke="var(--ink)" stroke-width="7" stroke-linecap="round"/><path d="M50 66 C50 48 36 40 22 42 C22 58 34 68 50 66 Z" fill="var(--ink)"/><path d="M50 58 C50 38 62 26 80 26 C80 46 68 58 50 58 Z" fill="#0EA5E9"/></g></svg>'
JS = """<script>
(function(){var L=['es','en','pt'],q=new URLSearchParams(location.search).get('lang'),n=(navigator.language||'es').slice(0,2),cur=L.indexOf(q)>=0?q:(L.indexOf(n)>=0?n:'es');
function show(l){document.documentElement.lang=l;document.querySelectorAll('[data-l]').forEach(function(e){e.hidden=e.getAttribute('data-l')!==l});
document.querySelectorAll('.langs button').forEach(function(b){b.setAttribute('aria-pressed',b.getAttribute('data-go')===l)});
var t=document.querySelector('meta[data-t-'+l+']');if(t)document.title=t.getAttribute('data-t-'+l)}
document.querySelectorAll('.langs button').forEach(function(b){b.addEventListener('click',function(){var l=b.getAttribute('data-go');history.replaceState(null,'','?lang='+l+location.hash);show(l)})});
document.querySelector('.langs').hidden=false;show(cur)})();
</script>"""

def page(filename, titles, body_by_lang, home=False):
    meta = ''.join(f'data-t-{l}="{html.escape(titles[l])} · Clara" ' for l in LANGS)
    langs = ''.join(f'<button type="button" data-go="{l}" aria-pressed="false">{LANG_NAMES[l]}</button>' for l in LANGS)
    body = ''.join(f'<div data-l="{l}">{body_by_lang[l]}</div>' for l in LANGS)
    doc = f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(titles['es'])} · Clara</title>
<meta name="description" content="Clara: finanzas personales sin culpa.">
<meta {meta}>
<link rel="icon" href="favicon.png">
<style>{CSS}</style>
</head>
<body>
<div class="wrap">
<header><a class="brand" href="./">{LOGO}Clara</a><nav class="langs" hidden>{langs}</nav></header>
<main>{body}</main>
<footer>© Clara</footer>
</div>
{JS}
</body>
</html>
"""
    (OUT / filename).write_text(doc, encoding='utf-8')

def doc_body(data, lang):
    title, sections = data[lang]
    out = [f'<h1>{html.escape(title)}</h1><p class="updated">{UPDATED[lang]}</p>']
    for h, paras in sections:
        out.append(f'<h2>{html.escape(h)}</h2>')
        out.extend(f'<p>{p}</p>' for p in paras)
    out.append(f'<h2>{CONTACT[lang]}</h2><p>{CONTACT_TEXT[lang]}</p>')
    out.append(f'<p><a href="./">← {BACK[lang]}</a></p>')
    return ''.join(out)

page('privacidad.html', {l: PRIVACY[l][0] for l in LANGS}, {l: doc_body(PRIVACY, l) for l in LANGS})
page('terminos.html', {l: TERMS[l][0] for l in LANGS}, {l: doc_body(TERMS, l) for l in LANGS})

HOME = {
 'es': ('Clara', 'Finanzas personales sin culpa: recupera margen cada semana con retos cortos y buenos hábitos.', 'Política de privacidad', 'Cómo cuidamos tus datos.', 'Términos de uso', 'Las reglas para usar Clara.'),
 'en': ('Clara', 'Guilt-free personal finance: recover margin every week with short challenges and good habits.', 'Privacy Policy', 'How we look after your data.', 'Terms of Use', 'The rules for using Clara.'),
 'pt': ('Clara', 'Finanças pessoais sem culpa: recupere margem toda semana com desafios curtos e bons hábitos.', 'Política de privacidade', 'Como cuidamos dos seus dados.', 'Termos de uso', 'As regras para usar a Clara.'),
}
home_body = {l: f'<h1>{v[0]}</h1><div class="lead">{v[1]}</div><a class="card" href="privacidad.html"><strong>{v[2]}</strong><span>{v[3]}</span></a><a class="card" href="terminos.html"><strong>{v[4]}</strong><span>{v[5]}</span></a>' for l, v in HOME.items()}
page('index.html', {l: HOME[l][0] for l in LANGS}, home_body)
print('ok')
