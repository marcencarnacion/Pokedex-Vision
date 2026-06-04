from main import POKEMON_151
import requests
import os

os.makedirs(
    "shiny_sprites",
    exist_ok=True
)

SPECIAL_NAMES = {
    "Mr. Mime": "mrmime",
    "Farfetch'd": "farfetchd",
    "Nidoran F": "nidoranf",
    "Nidoran M": "nidoranm"
}

for pokemon in POKEMON_151:

    filename = SPECIAL_NAMES.get(
        pokemon,
        pokemon.lower()
            .replace(" ", "")
            .replace(".", "")
            .replace("'", "")
    )

    url = (
        "https://play.pokemonshowdown.com/"
        f"sprites/gen4-shiny/{filename}.png"
    )

    response = requests.get(url)

    if response.status_code == 200:

        with open(
            f"shiny_sprites/{pokemon}.png",
            "wb"
        ) as f:

            f.write(response.content)

        print(
            f"Downloaded shiny {pokemon}"
        )

    else:

        print(
            f"Missing shiny {pokemon}"
        )