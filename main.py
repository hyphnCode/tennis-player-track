import streamlit as st
from rapid_api import RapidAPI
from wbhook import WbHook

RE7_URL = "https://n8n.jedha.co/webhook-test/demo-day-ahk"
PROD_URL = "https://n8n.jedha.co/webhook/demo-day-ahk"

tennisAPI = RapidAPI(nb_of_players=5)

try:
    players = ["1. Alexandre Zverev (GER)", "2. Carlos Alcaraz (ESP)", "3. Jannik Sinner (ITA)", "4. Nick Kyrgios (ENG)", "5. HK Adlane"]
    #players = tennisAPI.getPlayers()

    st.title("Tennis Player Pulse")

    #Liste de choix des joueurs
    choice = st.selectbox(
        "Choisissez un joueur parmi les {} meilleurs joueurs".format(len(players)),
        players
    )
    
    player =  str(choice).split(".")[1].split("(")[0].strip()

    #Adresse mail
    email = st.text_input(
        "email",
        placeholder="example@gmail.com"
    )


    jsonParams = {
        "player": player,
        "requester": str(email),
    }

    wbhook = WbHook(wbh_url=PROD_URL, params=jsonParams)

    if st.button("Lancer"):
        
        wbhook.start()

        if wbhook.getStatusCode() == 200:
            data = wbhook.getJsonResponse()
            topics = data["topics"]
            st.container().subheader("News for {}".format(player))
            for topic in topics:
                with st.container(border=True):
                    st.subheader(topic["title"])
                    st.caption(f"{topic['category']} - {topic['importance_label']}")
                    st.markdown(f"*{topic['summary']}*")

        else:
            st.error("Unexpected error")
            st.expander("More details").code(wbhook.getJsonResponse())

except Exception as e:
    st.error("Unexpected error")
    st.expander("More details").code(str(e))


    




