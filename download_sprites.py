from main import POKEMON_151
import requests
import os

os.makedirs("sprites", exist_ok=True)

for pokemon in POKEMON_151:

    filename = (
        pokemon
        .lower()
        .replace(" ", "")
        .replace(".", "")
        .replace("'", "")
        .replace("♀", "f")
        .replace("♂", "m")
    )

    url = (
        "https://play.pokemonshowdown.com/"
        f"sprites/gen4/{filename}.png"
    )

    try:

        response = requests.get(url)

        if response.status_code == 200:

            with open(
                f"sprites/{pokemon}.png",
                "wb"
            ) as f:

                f.write(response.content)

            print(
                f"Downloaded {pokemon}"
            )

        else:

            print(
                f"Missing {pokemon}"
            )

    except Exception as e:

        print(
            pokemon,
            e
        )