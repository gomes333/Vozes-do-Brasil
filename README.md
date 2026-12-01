![Logo Vozes do Brasil](logo.png)

# 🌎 Vozes do Brasil

## 🎯 Projeto: A diversidade cultural brasileira em um site interativo

![Python](https://img.shields.io/badge/Python-1F3340?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-A6462F?style=for-the-badge&logo=streamlit&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-C28A2E?style=for-the-badge&logo=plotly&logoColor=white)
![GitHub](https://img.shields.io/badge/GitHub-222222?style=for-the-badge&logo=github&logoColor=white)

Cultura, identidade e resistência: dos povos indígenas à capoeira, das festas populares à música, tudo em um mapa interativo do Brasil!

🔗 [Acesse o site](https://vozes-do-brasil-kcun3g8mqzqk999fxheqg9.streamlit.app/)

## 📋 Descrição do Projeto

O **Vozes do Brasil** é um site informativo sobre a diversidade cultural brasileira, com foco em cultura indígena, cultura afro-brasileira, capoeira, festas populares, culinária e música. O grande diferencial é o **mapa interativo**, que mostra as culturas e tradições de cada região do país.

O projeto foi feito com **Python e Streamlit**, usando dicionários para organizar os dados, e tem um visual com tons terrosos inspirados na arte popular brasileira.

## 🎛️ Funcionalidades

- [x] **Mapa interativo**: escolha uma região e veja povos, festas, culinária, música e lugares em destaque
- [x] **Cultura indígena**: povos, rituais, línguas, direitos e vozes de hoje
- [x] **Cultura afro-brasileira**: religiões de matriz africana, quilombos, pensadores e artistas
- [x] **História da capoeira**: linha do tempo de 1890 a 2014, estilos e instrumentos
- [x] **Festas populares**: 15 festas, com filtro por região
- [x] **Culinária brasileira**: pratos por região e heranças de ingredientes
- [x] **Música e manifestações**: seleção de gênero que atualiza a lista de artistas
- [x] **Linha do tempo da resistência**: marcos de luta e conquista, de 1500 a 2023
- [x] **Menu lateral**: navegação simples entre todas as seções

## 💻 Tecnologias

| Tecnologia | Uso |
|---|---|
| Python | Lógica do site e organização dos dados |
| Streamlit | Interface web, menu lateral, abas e caixas de seleção |
| Plotly | Mapa interativo das regiões |
| CSS | Paleta de cores, cards e tipografia |
| Streamlit Community Cloud | Hospedagem gratuita do site |

## 🎨 Exemplo de Estrutura de Dados

Todo o conteúdo vem de dicionários Python, simples de editar:

```python
MUSICA = {
    "Samba": ["Cartola", "Clementina de Jesus", "Dona Ivone Lara"],
    "Forró e Baião": ["Luiz Gonzaga", "Dominguinhos", "Marinês"],
    # adicione mais gêneros e artistas aqui!
}

genero = st.selectbox("Escolha um gênero", list(MUSICA))
artista = st.selectbox("Artistas desse gênero", MUSICA[genero])
```

## 📁 Estrutura do Repositório

```
Vozes-do-Brasil/
├── app.py              # Site completo
├── logo.png            # Logo do projeto
├── requirements.txt    # Dependências
├── Link para Site.txt  # Endereço do site publicado
├── README.md           # Este arquivo
└── .streamlit/
    └── config.toml     # Tema de cores
```

## 🚀 Como executar

**Localmente:**

```bash
pip install -r requirements.txt
streamlit run app.py
```

**Online:** publique em [share.streamlit.io](https://share.streamlit.io), conectando este repositório e escolhendo o arquivo `app.py`. Depois, cole o link no arquivo `Link para Site.txt`.

## 🔮 Próximos passos

- Adicionar um quiz sobre a cultura brasileira
- Incluir mais povos, festas e artistas
- Criar uma seção sobre literatura e artes visuais
- Adicionar fotos e áudios de manifestações culturais

## 📚 Fontes de referência

IBGE (Censo 2022), IPHAN e UNESCO. Projeto com fins educativos.

## 👨‍💻 Autor

Feito por [gomes333](https://github.com/gomes333).

⭐ Se gostou do projeto, deixe uma estrela no repositório! ⭐
