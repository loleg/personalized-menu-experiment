import gradio as gr


def personalize_menu(preferences, ingredients):
    # Sende die Eingaben an das Backend
    response = gr.request_to_endpoint(
        "http://localhost:8000/personalize",
        inputs=[preferences.value, ingredients.value],
    )
    # Simuliere eine Rückgabe (in der Produktion würden Sie die API-Antwort erhalten)
    if response.success:
        return f"Hier ist Ihr personalisiertes Menü:\n{response.json()['recipes']}"
    else:
        return "Leider ist die Verbindung zum Backend fehlgeschlagen. Bitte überprüfen Sie Ihre Internetverbindung."


# Gradio App
with gr.Blocks() as menu:
    # Eingabe für Kundenpräferenzen
    preferences = gr.Textbox(
        label="Ihre Ernährungspräferenzen (z.B. vegan, glutenfrei, etc.):",
        placeholder="vegan",
    )
    preferences_input = gr.Textbox(
        label="Ihre Lieblingszutaten (z.B. Quinoa, Tomaten):",
        placeholder="Quinoa, Tomaten, ...",
        #    default="Quinoa, Tomaten",
    )

    # Simulation der Produktverfügbarkeit
    product_availability = {
        "Quinoa": True,
        "Tomaten": True,
        "Gurke": True,
        "Avocado": True,
        # Weitere Produkte...
    }

    # Personalisierung und Ausgabe
    # response = gr.server(
    #    "personalize_menu", inputs=[preferences, preferences_input], outputs="text"
    # )

    # response.map(personalize_menu)

menu.launch(share=True)
# if __name__ == "__main__":
#    gr.launch(personalize_menu_input, api_key="YOUR_API_KEY", live=True)
