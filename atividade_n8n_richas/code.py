# infos
DESTINATARIO = 'richardprogs@gmail.com'
DATA_FORMATURA = (2026, 12, 15)
LINK = 'https://gimenezb4tze.github.io/atividade_n8n_richas/'

def dias_desde_epoca(ano, mes, dia):
    """Conta os dias desde 01/01/1970 (substitui o datetime, que o n8n bloqueia)."""
    if mes <= 2:
        ano -= 1
    era = ano // 400
    yoe = ano - era * 400
    doy = (153 * ((mes + 9) % 12) + 2) // 5 + dia - 1
    doe = yoe * 365 + yoe // 4 - yoe // 100 + doy
    return era * 146097 + doe - 719468
# data vem do trigger aqui
timestamp = _items[0]["json"]["timestamp"]
ano, mes, dia = int(timestamp[0:4]), int(timestamp[5:7]), int(timestamp[8:10])

dias = dias_desde_epoca(*DATA_FORMATURA) - dias_desde_epoca(ano, mes, dia)

# assunto
if dias > 1:
    assunto = 'Oiee, lembra do que pediu?'
elif dias == 1:
    assunto = 'Amanha é o dia!!!'
else:
    assunto = 'Hoje é o dia!!!'

# email
html = f"""
<table width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="#000000" style="background:#000000">
  <tr>
    <td align="center" style="padding:56px 16px">

      <p style="margin:0 0 32px;font-family:'Courier New',monospace;font-size:28px;letter-spacing:6px;color:#ff0000;text-shadow:0 0 8px #ff0000"> abra o ritual se tiver coragem </p>

      <a href="{LINK}" style="display:inline-block;padding:14px 44px;background:#ff0000;border:2px solid #ff0000;color:#000000;font-family:'Courier New',monospace;font-size:18px;font-weight:bold;letter-spacing:4px;text-decoration:none">
        ritual
      </a>

    </td>
  </tr>
</table>
"""

# resultado para o proximo nó
return [{
    "json": {
        "destinatario": DESTINATARIO,
        "dias": dias,
        "assunto": assunto,
        "html": html,
        "enviar": dias >= 0,
    }
}]