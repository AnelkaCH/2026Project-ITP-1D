import streamlit as st

# CSS styling

CSS = """
<style>
/* Colours, keep in sync with config.toml */
:root {
    --accent: #b53f44;        /* main red */
    --accent-hover: #c9575c;  /* button hover */
    --cream: #F7F1E3;         /* light background */
    --cream-border: #E3D6B8;  /* banner outline */
    --muted-text: #6B5A45;    /* banner subtitle */
    --box-radius: 0;          /* box corners */
}

/* Box corners */
[data-testid="stVerticalBlockBorderWrapper"],
[data-testid="stVerticalBlock"] {
    border-radius: var(--box-radius);
}

/* Load the Cinzel font from Google Fonts */
@import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@500;700&display=swap');

/* Heading font */
h1, h2, h3 {
    font-family: 'Cinzel', Georgia, serif;
}

/* Page title banner */
.title {
    text-align: center;
    padding: 2.5rem 1.5rem;
    border-radius: 20px 20px 0 0;  /* round top corners only */
    background: var(--cream);
    border: 1px solid var(--cream-border);
    margin-bottom: 2rem;
}

/* Banner heading */
.title h1 {
    margin: 0;
    color: var(--accent);
}

/* Banner subtitle */
.title p {
    margin: 0.5rem 0 0 0;
    color: var(--muted-text);
    font-size: 1.05rem;
}

/* Main page width and top space */
.block-container {
    max-width: 1200px;
    padding-top: 3rem;
}

/* Images at a fixed height */
.stImage img {
    width: 100%;
    height: 200px;
    object-fit: contain;
    border-radius: 10px;
}

/* Subheaders are red */
h3 {
    color: var(--accent);
}

/* Red buttons */
.stButton button,
.stFormSubmitButton button {
    background-color: var(--accent);
    color: white;
    border: none;
    border-radius: 10px;
    font-weight: 600;
    transition: 0.2s ease;
}

/* Lighter red on hover */
.stButton button:hover,
.stFormSubmitButton button:hover {
    background-color: var(--accent-hover);
    color: white;
}

/* Stack the slides on top of each other */
.st-key-carousel {
    display: grid;
    grid-template-columns: minmax(0, 1fr);  /* one column */
}

/* Every slide in the same spot */
.st-key-carousel > * {
    grid-area: 1 / 1;
    width: 100%;
}

/* Hide slides and fade between them */
[class*="st-key-slide_"] {
    opacity: 0;
    transition: opacity 0.8s ease-in-out;
}

/* Bigger carousel images */
.st-key-carousel .stImage img {
    height: 500px;
    background: var(--cream);
    border-radius: 0;
}

/* Smaller layout on phones */
@media (max-width: 640px) {
    .block-container {
        padding-left: 1rem;
        padding-right: 1rem;
    }

    .title {
        padding: 2rem 1rem;
    }

    .title h1 {
        font-size: 1.7rem;
    }

    .stImage img {
        height: 180px;
    }

    .st-key-carousel .stImage img {
        height: 260px;
    }
}

</style>
"""

# Add the CSS to the page
def apply_theme():
    st.markdown(CSS, unsafe_allow_html=True)