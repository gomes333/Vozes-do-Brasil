import os
import streamlit as st
import plotly.graph_objects as go

st.set_page_config(page_title="Vozes do Brasil", page_icon="logo.png" if os.path.exists("logo.png") else "🌎", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@500;700;900&family=Inter:wght@400;500;600&display=swap');
html, body, [class*="css"] { font-family: 'Inter', sans-serif; }
h1, h2, h3 { font-family: 'Playfair Display', serif !important; color: #2A1F1A; }
.hero { background: #1F3340; padding: 56px 48px; border-radius: 6px; border-bottom: 5px solid #C28A2E; margin-bottom: 28px; }
.hero h1 { color: #F5EFE6 !important; font-size: 3.2rem; margin: 0; font-weight: 900; }
.hero p { color: #E6D9C3; font-size: 1.2rem; margin: 10px 0 0 0; max-width: 780px; }
.card { background: #FFFDF9; border: 1px solid #E4D8C5; border-top: 3px solid #A6462F; padding: 18px 20px; border-radius: 4px; height: 100%; margin-bottom: 14px; }
.card h4 { font-family: 'Playfair Display', serif; color: #1F3340; margin: 0 0 6px 0; font-size: 1.1rem; }
.card p { color: #4A3C33; font-size: .95rem; line-height: 1.55; margin: 0; }
.stat { text-align: center; padding: 18px; background: #EFE5D3; border-radius: 4px; }
.stat b { font-family: 'Playfair Display', serif; font-size: 2rem; color: #A6462F; display: block; }
.stat span { font-size: .85rem; color: #4A3C33; }
.tl { border-left: 3px solid #C28A2E; padding: 2px 0 14px 18px; margin-left: 6px; }
.tl b { color: #A6462F; }
.quote { border-left: 4px solid #A6462F; padding: 8px 18px; font-family: 'Playfair Display', serif; font-size: 1.2rem; color: #1F3340; background: #F0E7D6; margin: 18px 0; }
</style>
""", unsafe_allow_html=True)


def cards(itens, cols=3):
    for i in range(0, len(itens), cols):
        linha = st.columns(cols)
        for col, (t, d) in zip(linha, itens[i:i + cols]):
            col.markdown(f'<div class="card"><h4>{t}</h4><p>{d}</p></div>', unsafe_allow_html=True)


def linha_tempo(eventos):
    for ano, txt in eventos:
        st.markdown(f'<div class="tl"><b>{ano}</b> — {txt}</div>', unsafe_allow_html=True)


def stats(itens):
    for col, (n, d) in zip(st.columns(len(itens)), itens):
        col.markdown(f'<div class="stat"><b>{n}</b><span>{d}</span></div>', unsafe_allow_html=True)


def citacao(t):
    st.markdown(f'<div class="quote">{t}</div>', unsafe_allow_html=True)


# ------------------------------------------------------------------ DADOS
REGIOES = {
    "Norte": dict(c=(-3.5, -62.0), cor="#4F7A5A",
        resumo="Floresta, rios e encantaria: a região onde vivem muitos povos indígenas e onde a cultura ribeirinha molda a vida, a comida e as festas.",
        povos="Tikuna, Yanomami, Kayapó, Munduruku, Baniwa e centenas de comunidades ribeirinhas e quilombolas.",
        festas="Festival de Parintins (Garantido x Caprichoso), Círio de Nazaré (Belém), Sairé (Alter do Chão), Marabaixo (Amapá).",
        comida="Tacacá, pato no tucupi, maniçoba, peixes amazônicos, farinha de mandioca, açaí com peixe e farinha.",
        musica="Carimbó, lundu marajoara, guitarrada, tecnobrega, boi-bumbá.",
        lugares=[("Belém", -1.455, -48.49, "Círio de Nazaré, Ver-o-Peso e o carimbó."),
                 ("Manaus", -3.12, -60.02, "Encontro das Águas e forte presença de povos indígenas urbanos."),
                 ("Parintins", -2.63, -56.74, "Palco do maior festival de boi-bumbá do país."),
                 ("Alter do Chão", -2.50, -54.95, "Festa do Sairé e tradições ribeirinhas."),
                 ("Macapá", 0.035, -51.07, "Marabaixo e a cultura afro-amapaense.")]),
    "Nordeste": dict(c=(-9.0, -40.0), cor="#C28A2E",
        resumo="Berço da formação colonial e da cultura afro-brasileira, com sertão, litoral e recôncavo e uma enorme diversidade musical.",
        povos="Pataxó, Xukuru, Potiguara, Fulni-ô, quilombolas (como os de Palmares e do Recôncavo).",
        festas="Carnaval de Olinda e Salvador, São João (Caruaru e Campina Grande), Bumba-meu-boi (MA), Lavagem do Bonfim, Festa de Iemanjá, Boa Morte (Cachoeira).",
        comida="Acarajé, vatapá, caruru, moqueca baiana, baião de dois, carne de sol, tapioca, cuscuz, queijo coalho.",
        musica="Forró, baião, frevo, maracatu, axé, samba de roda, coco, manguebeat, repente.",
        lugares=[("Salvador", -12.97, -38.51, "Candomblé, capoeira, acarajé e a maior população negra fora da África."),
                 ("Recife e Olinda", -8.01, -34.86, "Frevo, maracatu e o manguebeat."),
                 ("São Luís", -2.53, -44.30, "Centro histórico, reggae e o bumba-meu-boi."),
                 ("Caruaru", -8.28, -35.97, "Forró, artesanato em barro e São João."),
                 ("Cachoeira (BA)", -12.60, -38.96, "Irmandade da Boa Morte e samba de roda."),
                 ("Serra da Barriga", -9.16, -36.02, "Onde ficava o Quilombo dos Palmares."),
                 ("Juazeiro do Norte", -7.21, -39.32, "Romarias e cordel.")]),
    "Centro-Oeste": dict(c=(-15.5, -53.5), cor="#A6462F",
        resumo="Cerrado e Pantanal: cultura sertaneja, tropeira e indígena, com festas religiosas centenárias.",
        povos="Xavante, Bororo, Terena, Kayapó, Guarani-Kaiowá e os povos do Alto Xingu.",
        festas="Cavalhadas e Festa do Divino (Pirenópolis), Procissão do Fogaréu (Goiás), cururu e siriri (Cuiabá), Kuarup (Alto Xingu).",
        comida="Pequi, galinhada, empadão goiano, pamonha, peixes do Pantanal, arroz com pequi.",
        musica="Música sertaneja, viola de cocho, cururu, siriri, guarânia.",
        lugares=[("Pirenópolis", -15.85, -48.96, "Cavalhadas e Festa do Divino."),
                 ("Cidade de Goiás", -15.93, -50.14, "Procissão do Fogaréu e centro histórico."),
                 ("Cuiabá", -15.60, -56.10, "Cururu, siriri e viola de cocho."),
                 ("Alto Xingu", -12.50, -53.00, "Terra de vários povos e do ritual do Kuarup."),
                 ("Brasília", -15.79, -47.88, "Arquitetura modernista e encontro de migrações do país inteiro.")]),
    "Sudeste": dict(c=(-20.5, -45.0), cor="#1F3340",
        resumo="Região do ouro, do café e das grandes metrópoles: sede do samba, do barroco mineiro e da cultura urbana periférica.",
        povos="Guarani, Krenak, Pataxó, Tupiniquim, quilombolas e comunidades de jongo.",
        festas="Carnaval do Rio e de SP, Semana Santa de Ouro Preto, Vesperata (Diamantina), Congado (MG), Festa de Iemanjá (Praia Grande/Rio).",
        comida="Feijoada, pão de queijo, feijão tropeiro, angu, moqueca capixaba, pastel, pizza paulistana.",
        musica="Samba, choro, bossa nova, MPB, tropicália, rap, funk carioca, jongo, congado.",
        lugares=[("Rio de Janeiro", -22.91, -43.17, "Berço do samba, da bossa nova e do funk."),
                 ("São Paulo", -23.55, -46.63, "Hip-hop, imigrações e a maior metrópole do país."),
                 ("Ouro Preto", -20.39, -43.50, "Barroco de Aleijadinho e Semana Santa."),
                 ("Diamantina", -18.24, -43.60, "Vesperata e raízes de Juscelino Kubitschek."),
                 ("Paraty", -23.22, -44.71, "Festa do Divino e quilombos."),
                 ("Vitória", -20.32, -40.34, "Congo capixaba e moqueca.")]),
    "Sul": dict(c=(-27.5, -51.5), cor="#7A5C8A",
        resumo="Fronteira, pampa e imigração: tradições gaúchas, guarani, alemãs, italianas, polonesas e a herança afro do litoral.",
        povos="Guarani, Kaingang, Xokleng, além de comunidades quilombolas.",
        festas="Oktoberfest (Blumenau), Festival de Dança de Joinville, Semana Farroupilha, Boi de Mamão (SC), Festa da Uva (Caxias do Sul).",
        comida="Churrasco, chimarrão, barreado, cuca, pinhão, camarão do litoral catarinense, vinhos.",
        musica="Música nativista, vanerão, milonga, fandango caiçara, polca.",
        lugares=[("Porto Alegre", -30.03, -51.23, "Tradição gaúcha, chimarrão e Semana Farroupilha."),
                 ("Blumenau", -26.92, -49.07, "Herança alemã e Oktoberfest."),
                 ("Joinville", -26.30, -48.85, "Maior festival de dança do mundo."),
                 ("Florianópolis", -27.60, -48.55, "Boi de mamão e cultura açoriana."),
                 ("São Miguel das Missões", -28.55, -54.55, "Ruínas jesuítico-guaranis."),
                 ("Curitiba", -25.43, -49.27, "Imigração polonesa e ucraniana.")]),
}

MUSICA = {
    "Samba": ["Cartola", "Clementina de Jesus", "Dona Ivone Lara", "Paulinho da Viola", "Beth Carvalho", "Zeca Pagodinho", "Alcione"],
    "Choro": ["Pixinguinha", "Chiquinha Gonzaga", "Jacob do Bandolim", "Waldir Azevedo", "Hamilton de Holanda"],
    "Bossa Nova": ["João Gilberto", "Tom Jobim", "Vinicius de Moraes", "Nara Leão", "Carlos Lyra"],
    "MPB e Tropicália": ["Caetano Veloso", "Gilberto Gil", "Gal Costa", "Milton Nascimento", "Elis Regina", "Maria Bethânia", "Tom Zé"],
    "Forró e Baião": ["Luiz Gonzaga", "Dominguinhos", "Jackson do Pandeiro", "Marinês", "Alceu Valença", "Elba Ramalho"],
    "Manguebeat e Maracatu": ["Chico Science & Nação Zumbi", "Mestre Ambrósio", "Maracatu Nação Pernambuco", "Lenine"],
    "Rap e Hip-Hop": ["Racionais MC's", "Emicida", "Djonga", "Criolo", "Karol Conká", "Rincon Sapiência", "Mano Brown"],
    "Música indígena": ["Kaê Guajajara", "Brô MC's", "Djuena Tikuna", "Katú Mirim", "Xamã"],
    "Voz feminina e resistência": ["Elza Soares", "Leci Brandão", "Mônica Salmaso", "Rachel Reis", "Liniker", "Jup do Bairro"],
    "Carimbó e Música do Norte": ["Pinduca", "Dona Onete", "Mestre Verequete", "Aíla", "Gaby Amarantos"],
}

ESTILOS = [
    ("Samba", "Nasce entre comunidades negras da Bahia e do Rio no início do século XX. 'Pelo Telefone' (1916) é considerado o primeiro samba gravado. O samba de roda do Recôncavo é patrimônio da humanidade pela UNESCO."),
    ("Choro", "Surgido no Rio do século XIX, é considerado o primeiro gênero urbano de música popular do Brasil, fruto do encontro de polca, lundu e modinha."),
    ("Bossa Nova", "Em 1958, 'Chega de Saudade' (João Gilberto) abre o movimento que levou o violão brasileiro ao mundo."),
    ("Tropicália", "Movimento de 1967-68 de Caetano, Gil, Gal, Os Mutantes e Tom Zé, que misturou tradição, guitarra elétrica e crítica política em plena ditadura."),
    ("Forró e Baião", "Luiz Gonzaga levou o baião do sertão ao país a partir dos anos 1940. A sanfona, o triângulo e a zabumba formam o trio básico."),
    ("Rap nacional", "Das periferias de São Paulo nos anos 80-90, com os Racionais MC's, transformou denúncia social em poesia urbana."),
]

# ------------------------------------------------------------------ SIDEBAR
st.sidebar.image("logo.png") if os.path.exists("logo.png") else None
st.sidebar.markdown("### Navegue")
SECOES = ["Início", "Mapa interativo", "Cultura indígena", "Cultura afro-brasileira", "História da capoeira",
          "Festas populares", "Culinária brasileira", "Música e manifestações", "Linha do tempo da resistência"]
secao = st.sidebar.selectbox("Escolha uma seção", SECOES)
st.sidebar.caption("Dados de referência: IBGE (Censo 2022), IPHAN e UNESCO. Projeto educativo.")

# ------------------------------------------------------------------ SEÇÕES
if secao == "Início":
    st.markdown('<div class="hero"><h1>Vozes do Brasil</h1><p>Cultura, identidade e resistência. Um passeio pela diversidade de um país feito de muitos povos, muitos ritmos e muitas histórias.</p></div>', unsafe_allow_html=True)
    stats([("1,7 mi", "pessoas indígenas (Censo 2022)"), ("55%", "da população se declara preta ou parda (Censo 2022)"),
           ("274", "línguas indígenas registradas (Censo 2010)"), ("1,3 mi", "pessoas quilombolas (Censo 2022)")])
    st.write("")
    st.markdown("## Um país, muitas matrizes")
    st.write("A identidade brasileira não é única: ela nasce do encontro, quase sempre desigual, entre povos originários, africanos trazidos à força pela escravidão, colonizadores portugueses e, depois, imigrantes de vários continentes. Cada grupo deixou marcas na língua, na comida, na música, na fé e nos modos de viver. Ao mesmo tempo, cada um precisou resistir para manter sua cultura viva.")
    cards([("Povos originários", "Habitam o território há milênios e mantêm línguas, cosmologias e saberes que protegem florestas e rios."),
           ("Matriz africana", "Cerca de 4 a 5 milhões de africanos foram trazidos escravizados. Deles vêm o samba, a capoeira, o candomblé e boa parte do vocabulário e da culinária."),
           ("Herança europeia", "Portugueses, e depois italianos, alemães, poloneses e outros, influenciaram a língua, o catolicismo popular, as festas e a mesa do Sul e Sudeste."),
           ("Imigração asiática e árabe", "Japoneses chegaram em 1908 (navio Kasato Maru). Sírios, libaneses e outros povos árabes enriqueceram o comércio e a culinária."),
           ("Cultura periférica", "Hip-hop, funk, slam e grafite mostram a criatividade das periferias urbanas como forma de voz e pertencimento."),
           ("Patrimônio imaterial", "O Brasil reconhece saberes, celebrações e formas de expressão como patrimônio, com registros do IPHAN desde 2000.")])
    citacao("“A cultura brasileira é, ao mesmo tempo, memória e invenção: cada geração a recria sem deixar de honrar quem veio antes.”")
    st.info("Use o menu lateral para explorar cada tema. A seção **Mapa interativo** reúne as tradições de cada região.")

elif secao == "Mapa interativo":
    st.title("Mapa interativo das culturas do Brasil")
    st.write("Escolha uma região para aproximar o mapa e ver suas tradições. Passe o mouse sobre os pontos para conhecer lugares marcantes.")
    sel = st.selectbox("Região", ["Todas"] + list(REGIOES))
    fig = go.Figure()
    for nome, r in REGIOES.items():
        ativo = sel in ("Todas", nome)
        fig.add_trace(go.Scattermapbox(lat=[r["c"][0]], lon=[r["c"][1]], mode="markers+text", text=[nome], textposition="bottom center",
                                       marker=dict(size=36 if sel == nome else 24, color=r["cor"], opacity=0.9 if ativo else 0.3),
                                       textfont=dict(size=14, color="#2A1F1A"), hoverinfo="text", hovertext=[r["resumo"]], showlegend=False))
        if sel in ("Todas", nome):
            fig.add_trace(go.Scattermapbox(lat=[p[1] for p in r["lugares"]], lon=[p[2] for p in r["lugares"]], mode="markers",
                                           marker=dict(size=11, color="#2A1F1A"), hoverinfo="text",
                                           hovertext=[f"<b>{p[0]}</b><br>{p[3]}" for p in r["lugares"]], showlegend=False))
    centro, zoom = ((-14.5, -52.0), 3.3) if sel == "Todas" else (REGIOES[sel]["c"], 4.3)
    fig.update_layout(mapbox=dict(style="carto-positron", center=dict(lat=centro[0], lon=centro[1]), zoom=zoom),
                      margin=dict(l=0, r=0, t=0, b=0), height=560)
    st.plotly_chart(fig, use_container_width=True)
    if sel != "Todas":
        r = REGIOES[sel]
        st.markdown(f"## {sel}")
        st.write(r["resumo"])
        cards([("Povos e comunidades", r["povos"]), ("Festas e celebrações", r["festas"]),
               ("Culinária", r["comida"]), ("Música e manifestações", r["musica"])], cols=2)
        st.markdown("#### Lugares em destaque")
        for p in r["lugares"]:
            st.markdown(f"- **{p[0]}**: {p[3]}")
    else:
        for nome, r in REGIOES.items():
            with st.expander(f"{nome}: {r['resumo'][:70]}..."):
                st.write(r["resumo"])
                st.markdown(f"**Festas:** {r['festas']}\n\n**Culinária:** {r['comida']}\n\n**Música:** {r['musica']}")

elif secao == "Cultura indígena":
    st.title("Cultura indígena")
    st.write("Os povos indígenas são os primeiros habitantes do território brasileiro. Segundo o Censo 2022 do IBGE, são cerca de 1,7 milhão de pessoas, aproximadamente 0,83% da população. O Censo 2010 registrou 305 povos e 274 línguas, além de uma enorme variedade de modos de vida.")
    t1, t2, t3, t4 = st.tabs(["Povos", "Saberes e rituais", "Direitos e luta", "Vozes de hoje"])
    with t1:
        cards([("Yanomami", "Vivem em Roraima e no Amazonas, em uma das maiores terras indígenas do país. Conhecidos pelo xamanismo e pela defesa da floresta."),
               ("Tikuna", "Um dos povos mais numerosos da Amazônia brasileira, no Alto Solimões. Famosos pela arte em tururi e pelo ritual da Moça Nova."),
               ("Guarani", "Presentes no Sul, Sudeste e Centro-Oeste (Mbya, Kaiowá, Ñandeva). Deram ao Brasil palavras, a erva-mate e o chimarrão."),
               ("Kayapó", "Do Pará e Mato Grosso, reconhecidos pela pintura corporal e pela organização política na defesa do território."),
               ("Xavante", "Habitam o Mato Grosso, com a famosa corrida de toras e uma organização social em clãs e classes de idade."),
               ("Pataxó", "Povo do extremo sul da Bahia, protagonista da luta pelo território onde o Brasil foi 'descoberto' em 1500.")])
    with t2:
        cards([("Kuarup", "Ritual funerário do Alto Xingu que homenageia pessoas importantes mortas, com troncos de madeira que representam os falecidos."),
               ("Pintura corporal e grafismo", "Cada traço carrega significados de pertencimento, idade, aldeia e proteção espiritual."),
               ("Oralidade e mitos", "Histórias de origem do mundo, dos rios e dos animais transmitidas oralmente e que guardam conhecimento ambiental."),
               ("Línguas", "Principais troncos: tupi e macro-jê. Muitas línguas têm poucos falantes e estão em risco."),
               ("Agricultura e manejo", "Povos como os Kayapó manejam o cerrado e a floresta, criando as 'ilhas de mata' e terras pretas de índio."),
               ("Medicina tradicional", "Plantas medicinais, benzedeiras e pajés compõem sistemas de cura reconhecidos por estudiosos.")])
    with t3:
        st.write("A Constituição de 1988 (art. 231) reconhece aos povos indígenas seus direitos originários sobre as terras que tradicionalmente ocupam. Mesmo assim, a luta por demarcação e proteção contra invasões segue central. A Lei 11.645/2008 tornou obrigatório o ensino da história e cultura indígena nas escolas.")
        linha_tempo([("1910", "Criação do Serviço de Proteção aos Índios, idealizado por Rondon."),
                     ("1961", "Criação do Parque Indígena do Xingu."),
                     ("1988", "Constituição reconhece direitos originários dos povos indígenas."),
                     ("1992", "Homologação da Terra Indígena Yanomami."),
                     ("2008", "Lei 11.645 inclui a temática indígena nos currículos."),
                     ("2023", "Criação do Ministério dos Povos Indígenas.")])
    with t4:
        cards([("Ailton Krenak", "Pensador, ambientalista e escritor, autor de 'Ideias para adiar o fim do mundo'. Foi eleito para a Academia Brasileira de Letras em 2023."),
               ("Davi Kopenawa", "Xamã e porta-voz yanomami, autor de 'A Queda do Céu'."),
               ("Sônia Guajajara", "Liderança da APIB e primeira ministra dos Povos Indígenas do Brasil."),
               ("Daniel Munduruku", "Escritor com dezenas de livros sobre cultura e infância indígena."),
               ("Raoni Metuktire", "Cacique kayapó, conhecido mundialmente pela defesa da Amazônia."),
               ("Célia Xakriabá", "Educadora, ativista e deputada federal.")])

elif secao == "Cultura afro-brasileira":
    st.title("Cultura afro-brasileira")
    st.write("Entre os séculos XVI e XIX, entre 4 e 5 milhões de africanos foram trazidos escravizados ao Brasil, o maior número das Américas. A escravidão só foi abolida formalmente em 13 de maio de 1888 (Lei Áurea). Hoje, cerca de 55% dos brasileiros se declaram pretos ou pardos (Censo 2022).")
    t1, t2, t3 = st.tabs(["Religião e ancestralidade", "Resistência e quilombos", "Pensadores e artistas"])
    with t1:
        cards([("Candomblé", "Religião de matriz africana organizada em nações (Ketu, Jeje, Angola), com orixás, voduns e inquices. O Terreiro da Casa Branca, em Salvador, foi o primeiro terreiro tombado pelo IPHAN (1984)."),
               ("Umbanda", "Religião brasileira que une matrizes africanas, indígenas e do espiritismo, criada no início do século XX."),
               ("Orixás", "Iemanjá (mar), Oxum (águas doces), Xangô (justiça), Ogum (caminhos), Iansã (ventos), Oxalá (criação)."),
               ("Intolerância religiosa", "Os terreiros ainda sofrem ataques. A Lei 11.635/2007 instituiu o Dia Nacional de Combate à Intolerância Religiosa (21 de janeiro).")])
    with t2:
        st.write("Resistir era parte do cotidiano: fugas, revoltas, irmandades e a preservação de ritos em segredo.")
        linha_tempo([("1630-1695", "Quilombo dos Palmares na Serra da Barriga (AL), que chegou a abrigar milhares de pessoas. Zumbi morreu em 20/11/1695."),
                     ("1835", "Revolta dos Malês em Salvador, liderada por africanos muçulmanos."),
                     ("1850", "Lei Eusébio de Queirós proíbe o tráfico atlântico."),
                     ("1888", "Lei Áurea abole a escravidão, sem políticas de reparação."),
                     ("1944", "Abdias Nascimento funda o Teatro Experimental do Negro."),
                     ("1988", "Constituição reconhece o racismo como crime inafiançável e garante terras aos quilombolas (art. 68 do ADCT)."),
                     ("2003", "Lei 10.639 torna obrigatório o ensino de história e cultura afro-brasileira."),
                     ("2023", "20 de novembro, Dia da Consciência Negra, vira feriado nacional.")])
        st.write("O Censo 2022 contou, pela primeira vez, a população quilombola: cerca de 1,3 milhão de pessoas.")
    with t3:
        cards([("Luiz Gama", "Poeta e advogado que libertou centenas de escravizados nos tribunais."),
               ("Dandara", "Guerreira ligada a Palmares, símbolo da resistência feminina."),
               ("Lélia Gonzalez", "Intelectual que criou o conceito de 'amefricanidade'."),
               ("Abdias Nascimento", "Artista, político e criador do Teatro Experimental do Negro."),
               ("Carolina Maria de Jesus", "Autora de 'Quarto de Despejo' (1960), um retrato da vida na favela."),
               ("Conceição Evaristo", "Escritora que criou o conceito de 'escrevivência'.")])

elif secao == "História da capoeira":
    st.title("História da capoeira")
    st.write("A capoeira é luta, dança, jogo e música: uma criação afro-brasileira desenvolvida por africanos escravizados e seus descendentes, que se transformou em um dos maiores símbolos culturais do país no mundo.")
    linha_tempo([("Séculos XVII-XIX", "Surge entre africanos e afrodescendentes escravizados, em cidades e engenhos. A prática era vigiada e perseguida."),
                 ("1890", "O Código Penal da República criminaliza a capoeiragem, com prisão e castigos."),
                 ("1932", "Mestre Bimba funda a Luta Regional Baiana, mais tarde conhecida como capoeira Regional."),
                 ("1937", "A academia de Mestre Bimba é registrada oficialmente; a capoeira começa a ser aceita."),
                 ("1941", "Mestre Pastinha cria o Centro Esportivo de Capoeira Angola, preservando a tradição."),
                 ("2008", "O IPHAN registra a Roda de Capoeira e o Ofício dos Mestres de Capoeira como patrimônio cultural."),
                 ("2014", "A UNESCO inscreve a Roda de Capoeira como Patrimônio Cultural Imaterial da Humanidade.")])
    t1, t2 = st.tabs(["Estilos e instrumentos", "A roda"])
    with t1:
        cards([("Capoeira Angola", "Jogo mais baixo, lento e ritualizado, com forte ligação à ancestralidade. Mestre Pastinha é sua referência."),
               ("Capoeira Regional", "Mais atlética e rápida, criada por Mestre Bimba, com sequências de golpes e métodos de ensino."),
               ("Capoeira Contemporânea", "Mistura elementos das duas e é a mais praticada hoje, com graduação por cordas."),
               ("Berimbau", "Arco musical com cabaça que comanda o ritmo e o estilo do jogo."),
               ("Pandeiro e atabaque", "Mantêm o ritmo e a energia coletiva da roda."),
               ("Agogô e reco-reco", "Completam a orquestra e dão textura à bateria.")])
    with t2:
        st.write("A roda reúne jogadores e músicos em círculo. O mestre ou o berimbau gunga conduz o ritmo, e as ladainhas, chulas e corridos narram histórias e filosofias de vida. Nela, a malícia, a ginga e o respeito importam tanto quanto o golpe. Hoje a capoeira é ensinada em mais de 150 países.")
        citacao("“Capoeira é tudo que a boca come.” (dito popular atribuído a Mestre Pastinha)")

elif secao == "Festas populares":
    st.title("Festas populares")
    st.write("As festas populares unem fé, arte, música e comunidade. Muitas são patrimônio cultural reconhecido pelo IPHAN.")
    regiao = st.selectbox("Filtrar por região", ["Todas"] + list(REGIOES))
    FESTAS = [
        ("Carnaval", "Sudeste", "Do Rio à Bahia e Pernambuco, é a maior festa do país. O frevo de Pernambuco é patrimônio da humanidade (UNESCO, 2012)."),
        ("Festas Juninas", "Nordeste", "São João, Santo Antônio e São Pedro. Caruaru e Campina Grande são polos conhecidos, com quadrilha, forró e fogueira."),
        ("Festival de Parintins", "Norte", "Disputa entre os bois Garantido (vermelho) e Caprichoso (azul), no fim de junho."),
        ("Círio de Nazaré", "Norte", "Procissão em Belém no segundo domingo de outubro, reconhecida pelo IPHAN e pela UNESCO."),
        ("Bumba-meu-boi", "Nordeste", "Teatro popular que mistura música, dança e crítica social, registrado pelo IPHAN (2011)."),
        ("Lavagem do Bonfim", "Nordeste", "Em Salvador, em janeiro, mistura catolicismo e candomblé com baianas lavando as escadarias da igreja."),
        ("Festa de Iemanjá", "Nordeste", "Em 2 de fevereiro, no Rio Vermelho (Salvador), milhares oferecem flores e presentes ao mar."),
        ("Irmandade da Boa Morte", "Nordeste", "Em Cachoeira (BA), reúne mulheres negras em agosto, ligando fé católica e candomblé."),
        ("Cavalhadas e Festa do Divino", "Centro-Oeste", "Em Pirenópolis (GO), encenam a luta entre mouros e cristãos a cavalo."),
        ("Cururu e Siriri", "Centro-Oeste", "Danças e cantos de Mato Grosso, acompanhados de viola de cocho."),
        ("Congado e Folia de Reis", "Sudeste", "Cortejos de devoção ao Rosário e aos Reis Magos, com forte ancestralidade africana."),
        ("Vesperata", "Sudeste", "Em Diamantina (MG), músicos tocam das sacadas dos casarões à noite."),
        ("Oktoberfest", "Sul", "Em Blumenau (SC), celebra a imigração alemã com música, dança e cerveja."),
        ("Festival de Dança de Joinville", "Sul", "Considerado o maior festival de dança do mundo, reúne milhares de bailarinos."),
        ("Semana Farroupilha", "Sul", "Setembro no Rio Grande do Sul, com cavalgadas, fogo de chão e tradições gaúchas."),
    ]
    cards([(n, f"<i>{r}</i><br>{d}") for n, r, d in FESTAS if regiao in ("Todas", r)], cols=3)

elif secao == "Culinária brasileira":
    st.title("Culinária brasileira")
    st.write("A mesa brasileira é um mapa da história: mandioca e milho dos povos indígenas, dendê e quiabo africanos, açúcar e trigo europeus e temperos dos imigrantes.")
    t1, t2 = st.tabs(["Por região", "Ingredientes e heranças"])
    with t1:
        for nome, r in REGIOES.items():
            with st.expander(f"{nome}"):
                st.write(r["comida"])
        cards([("Acarajé", "Bolinho de feijão-fradinho frito no dendê, de origem africana e ligado ao candomblé. O ofício das baianas de acarajé é patrimônio do IPHAN desde 2005."),
               ("Tacacá", "Caldo amarelo de tucupi com goma, jambu e camarão, típico do Norte."),
               ("Feijoada", "Prato de feijão-preto com carnes, popular em todo o país e símbolo de encontro."),
               ("Pão de queijo", "Símbolo de Minas Gerais. O queijo artesanal mineiro também é patrimônio (IPHAN, 2008)."),
               ("Chimarrão", "Bebida de erva-mate herdada dos guaranis, símbolo gaúcho."),
               ("Moqueca", "Existem as versões baiana (com dendê) e capixaba (com urucum).")])
    with t2:
        cards([("Mandioca", "Base da alimentação indígena: farinha, tapioca, beiju, tucupi e goma."),
               ("Dendê e quiabo", "Trazidos pelos africanos, estão na base da cozinha baiana."),
               ("Milho", "Presente em pamonha, canjica, cuscuz e curau, especialmente nas festas juninas."),
               ("Cacau e café", "Produtos que marcaram a economia e a mesa do Brasil."),
               ("Pequi e açaí", "Frutos do cerrado e da Amazônia que hoje são conhecidos em todo o mundo."),
               ("Doces portugueses", "Quindim, brigadeiro (criação brasileira) e pudins mostram a herança lusa.")])

elif secao == "Música e manifestações":
    st.title("Música e manifestações culturais")
    st.write("A música brasileira nasce do encontro de ritmos indígenas, africanos e europeus. Explore os gêneros e artistas.")
    cols = st.columns([1, 2])
    with cols[0]:
        genero = st.selectbox("Escolha um gênero", list(MUSICA))
    with cols[1]:
        artista = st.selectbox("Artistas desse gênero", MUSICA[genero])
    st.success(f"Você escolheu **{artista}** ({genero}).")
    st.markdown("### Estilos que marcaram o país")
    cards(ESTILOS, cols=3)
    st.markdown("### Outras manifestações")
    cards([("Maracatu", "Cortejo afro-pernambucano de reis e rainhas do Congo, com alfaias e tambores."),
           ("Jongo", "Dança de roda de origem banto do Sudeste, patrimônio do IPHAN."),
           ("Carimbó", "Dança e música do Pará, registrada pelo IPHAN em 2014."),
           ("Cordel", "Poesia popular impressa em folhetos, forte no Nordeste."),
           ("Artesanato", "Barro de Mestre Vitalino, renda renascença, cerâmica indígena e cestaria."),
           ("Slam e Hip-hop", "Poesia falada e dança de rua, vozes das periferias.")])

elif secao == "Linha do tempo da resistência":
    st.title("Linha do tempo da resistência")
    st.write("A cultura brasileira também é fruto de lutas. Estes marcos mostram como povos e comunidades defenderam suas vozes.")
    linha_tempo([("1500", "Início da colonização. Começa a violência contra os povos originários."),
                 ("1630-1695", "Quilombo de Palmares resiste por décadas."),
                 ("1835", "Revolta dos Malês, em Salvador."),
                 ("1888", "Abolição da escravidão (Lei Áurea)."),
                 ("1890", "Capoeira é criminalizada."),
                 ("1922", "Semana de Arte Moderna valoriza a cultura brasileira."),
                 ("1944", "Teatro Experimental do Negro."),
                 ("1964-1985", "Ditadura militar: censura e exílio de artistas, mas também forte produção cultural de resistência."),
                 ("1988", "Constituição garante direitos culturais, indígenas e quilombolas."),
                 ("2003 e 2008", "Leis 10.639 e 11.645 incluem história afro-brasileira e indígena no ensino."),
                 ("2012", "Lei de Cotas amplia o acesso de pretos, pardos e indígenas às universidades federais."),
                 ("2014", "Roda de Capoeira vira patrimônio da humanidade."),
                 ("2022-2023", "Censo conta quilombolas pela primeira vez; 20 de novembro vira feriado nacional.")])
    citacao("Resistir é manter vivas as vozes que fazem o Brasil ser Brasil.")

st.markdown("---")
st.caption("Vozes do Brasil · Projeto educativo sobre a diversidade cultural brasileira.")
