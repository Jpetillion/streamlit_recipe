import streamlit as st
from chatbot_functies import chatbot_response

st.title("Mijn AI kookboek")
st.write("vraag een recept aan")

form = st.form(key="user_settings")
with form:
    dish = st.text_input("Welk gerecht wil je maken?", key = "dish")
    event = st.selectbox("Voor welke gelegenheid?", ("vrienden", "een sjiek diner", "ontbijt", "een snelle lunch", "collega's", "een formeel event", "familie", "random"))
    number = st.selectbox("Voor hoeveel mensen?", (1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20))
    food_type = st.selectbox("Type", ("vegetarisch", "veganistisch", "veggie, vegan, normaal, maakt niet uit"))
    cooking_style = st.selectbox("Welke keuken?", ("Franse", "Engelse", "Continental", "Amerikaanse", "Mexicaanse", "Indische", "Thaise", "Italiaanse", "Spaanse", "Jamaicaanse", "Belizeaanse", "Guatemalteekse", "Columbiaanse", "Braziliaanse", "Duitse", "Zwitserse", "Palestijnse", "random"))
    writing_style = st.selectbox("Welke schrijfstijl?", ("Rick van Rick and Morty", "Bredero", "Geoffrey Chaucer", "Shakespeare", "Louis Paul Boon", "Herman Brusselmans", "Virginia Woolf", "Umberto Eco", "Jan Arends", "een doordeweekse Vlaming", "een Hollander", "een Mexicaan", "een Guatemalteekse K'iche spreker", "een Italiaan", "een Duitse nazi soldaat", "Ulrike Meinhof van Bader-Meinhof", "een Turkse huisvrouw", "een Palestijnse held", "random"))

    generate_button = form.form_submit_button("Kook voor mij")
    if generate_button:
        with st.spinner("denken..."):
            PROMPT = f'''Je bent een michelin kok gespecialiseerd in gezonde natuurlijke voeding en je legt de receptuur uit voor {dish}, dat gemaakt wordt voor {event} gelegenheid, voor {number} personen, van het type {food_type} met {cooking_style} keukenstijl. Je antwoordt in de taal die {writing_style} spreekt, en eveneens in de stijl en gedachtengoed van {writing_style}.'''
            response = chatbot_response(PROMPT)
        st.write(response)
