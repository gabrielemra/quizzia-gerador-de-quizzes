
import streamlit as st

# -----------------------------------------
# 1. CONFIGURACOES DA PAGINA
# -----------------------------------------

st.set_page_config(
    page_title="QuizIA | Aprender pode ser divertido!",
    page_icon="🧠",
    layout="wide"
)


# -----------------------------------------
# 2. IDENTIDADE VISUAL
# -----------------------------------------

st.markdown("""
<style>

/* Fundo da aplicacao */
.stApp {
    background-color: #FFF9F2;
}

/* Limita a largura do conteudo */
.block-container {
    max-width: 1150px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* Titulos */
h1, h2, h3 {
    color: #4B287F !important;
}

/* Textos */
p, label, span {
    color: #28243A;
}

/* Cartoes */
div[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: #FFFFFF;
    border: 1px solid #E9DDF7;
    border-radius: 20px;
    padding: 16px;
}

/* Campos de texto */
.stTextArea textarea {
    background-color: #FFFCFF;
    border: 1px solid #D9C7F2;
    border-radius: 12px;
}

/* Caixas de selecao */
.stSelectbox div[data-baseweb="select"] > div {
    background-color: #FFFCFF;
    border-radius: 10px;
}

/* Botao principal */
.stFormSubmitButton button {
    background-color: #6C4AB6;
    color: white;
    border: none;
    border-radius: 12px;
    min-height: 48px;
    font-weight: bold;
}

/* Efeito ao passar o mouse */
.stFormSubmitButton button:hover {
    background-color: #55358F;
    color: white;
}

/* Barra de divisao */
hr {
    border-color: #E9DDF7;
}

</style>
""", unsafe_allow_html=True)


# -----------------------------------------
# 3. APRESENTACAO DO QUIZIA
# -----------------------------------------

col_mascote, col_conteudo = st.columns(
    [0.85, 1.15],
    gap="large",
    vertical_alignment="center"
)


# -----------------------------------------
# 4. AREA DO MASCOTE
# -----------------------------------------

with col_mascote:

    st.image(
        "assets/neurito.webp",
        width=360
    )

    st.markdown(
        "<h3 style='text-align:center;'>Oi! Eu sou o Neurito!</h3>",
        unsafe_allow_html=True
    )

    st.markdown(
        "<p style='text-align:center;'>"
        "Seu companheiro na jornada do conhecimento."
        "</p>",
        unsafe_allow_html=True
    )


# -----------------------------------------
# 5. TITULO E APRESENTACAO
# -----------------------------------------

with col_conteudo:

    st.title("🧠 QuizIA")

    st.subheader("Aprender pode ser divertido!")

    st.write(
        "Transforme seus conteúdos de estudo em quizzes "
        "e descubra o quanto você já aprendeu."
    )

    st.divider()

    # -------------------------------------
    # 6. FORMULARIO DO QUIZ
    # -------------------------------------

    with st.container(border=True):

        st.markdown("### Vamos estudar?")

        st.caption(
            "Preencha as informações abaixo para preparar seu quiz."
        )

        with st.form("formulario_quiz"):

            # Conteudo de estudo
            conteudo = st.text_area(
                "Cole aqui seu conteúdo de estudo:",
                placeholder=(
                    "Exemplo: Python é uma linguagem de "
                    "programação utilizada em diversas áreas..."
                ),
                height=150
            )

            # Categoria e idioma
            col_categoria, col_idioma = st.columns(2)

            with col_categoria:

                categoria = st.selectbox(
                    "📖 Qual é a matéria?",
                    [
                        "Engenharia de Software",
                        "Python",
                        "Inglês",
                        "Outros"
                    ]
                )

            with col_idioma:

                idioma = st.selectbox(
                    "🌎 Idioma das perguntas:",
                    ["Português", "Inglês"]
                )

            # Quantidade e dificuldade
            col_quantidade, col_dificuldade = st.columns(2)

            with col_quantidade:

                quantidade = st.slider(
                    "❓ Quantas perguntas?",
                    min_value=3,
                    max_value=10,
                    value=5
                )

            with col_dificuldade:

                dificuldade = st.selectbox(
                    "⭐ Nível de dificuldade: ",
                    ["Fácil", "Médio", "Difícil"]
                )

            # Botao de envio
            gerar_quiz = st.form_submit_button(
                "✨ Gerar meu quiz",
                use_container_width=True
            )


# -----------------------------------------
# 7. PROCESSAMENTO DO FORMULARIO
# -----------------------------------------

if gerar_quiz:

    if not conteudo.strip():

        st.warning(
            "Opa! Você precisa inserir um conteúdo para estudar."
        )

    else:

        st.success(
            "Muito bem! Seu conteúdo foi recebido!"
        )

        st.markdown("### 📋 Resumo do seu quiz")

        resultado1, resultado2 = st.columns(2)

        with resultado1:

            st.write(f"**Matéria:** {categoria}")
            st.write(f"**Idioma:** {idioma}")

        with resultado2:

            st.write(f"**Perguntas:** {quantidade}")
            st.write(f"**Dificuldade:** {dificuldade}")

        st.info(
            "O Neurito está preparando o terreno! "
            "Em uma próxima etapa, vamos conectar a "
            "Inteligência Artificial para gerar suas perguntas."
        )


# -----------------------------------------
# 8. RODAPE
# -----------------------------------------

st.divider()

st.markdown(
    "<p style='text-align:center; color:#806C9C;'>"
    "QuizIA • Transformando conteúdos em aprendizado. 💜"
    "</p>",
    unsafe_allow_html=True
)
