<div align="center">
Vozes do Brasil
Cultura, identidade e resistência

Mostrar imagem Mostrar imagem Mostrar imagem Mostrar imagem

Um site para conhecer as muitas vozes que formam o Brasil.

</div>
Sobre o projeto

Vozes do Brasil é uma aplicação web educativa que apresenta a diversidade cultural brasileira: os povos indígenas, a herança afro-brasileira, a capoeira, as festas, a comida e a música de cada canto do país.

O grande diferencial é o mapa interativo: ao escolher uma região, o mapa aproxima e mostra suas tradições, lugares marcantes, festas, culinária e música.

Conteúdo
Seção	O que você encontra
Mapa interativo	Tradições de cada região, com pontos e lugares em destaque
Cultura indígena	Povos, rituais, línguas, direitos e vozes de hoje
Cultura afro-brasileira	Religiões de matriz africana, quilombos, pensadores e artistas
História da capoeira	Linha do tempo, estilos, instrumentos e a roda
Festas populares	15 festas, com filtro por região
Culinária brasileira	Pratos por região e heranças de ingredientes
Música e manifestações	Seleção de gênero que atualiza a lista de artistas
Linha do tempo da resistência	Marcos de luta e conquista, de 1500 a 2023
Tecnologias
Python: linguagem principal
Streamlit: interface web, navegação lateral e caixas de seleção
Plotly: mapa interativo
Dicionários Python: organização dos dados de regiões, gêneros e artistas
python
MUSICA = {
    "Samba": ["Cartola", "Clementina de Jesus", "Dona Ivone Lara"],
    "Forró e Baião": ["Luiz Gonzaga", "Dominguinhos", "Marinês"],
}
genero = st.selectbox("Escolha um gênero", list(MUSICA))
artista = st.selectbox("Artistas desse gênero", MUSICA[genero])
Como rodar
bash
git clone https://github.com/gomes333/NOME-DO-REPOSITORIO.git
cd NOME-DO-REPOSITORIO
pip install -r requirements.txt
streamlit run app.py
Como publicar
Suba esta pasta para o GitHub (Add file → Upload files).
Acesse share.streamlit.io e conecte o repositório.
Escolha app.py como arquivo principal.
Cole o link gerado no arquivo Link para Site.txt.
Estrutura de arquivos
.
├── app.py                  # aplicação principal
├── logo.png                # logo do projeto
├── requirements.txt        # dependências
├── Link para Site.txt      # link do site publicado
├── README.md               # este arquivo
└── .streamlit/
    └── config.toml         # tema de cores
Fontes de referência

IBGE (Censo 2022), IPHAN e UNESCO. Projeto com fins educativos.

<div align="center">

Feito por gomes333

</div>
