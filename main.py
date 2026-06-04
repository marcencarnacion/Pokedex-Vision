import cv2
import json
import random
import os
from datetime import datetime
from ultralytics import YOLO

# -----------------------------
# YOLO object detector
# -----------------------------

model = YOLO("yolov8n.pt")

POKEDEX_FILE = "my_pokedex.json"

# -----------------------------
# Original 151 Pokemon
# -----------------------------

POKEMON_151 = [
    "Bulbasaur", "Ivysaur", "Venusaur", "Charmander", "Charmeleon", "Charizard",
    "Squirtle", "Wartortle", "Blastoise", "Caterpie", "Metapod", "Butterfree",
    "Weedle", "Kakuna", "Beedrill", "Pidgey", "Pidgeotto", "Pidgeot",
    "Rattata", "Raticate", "Spearow", "Fearow", "Ekans", "Arbok",
    "Pikachu", "Raichu", "Sandshrew", "Sandslash", "Nidoran F", "Nidorina",
    "Nidoqueen", "Nidoran M", "Nidorino", "Nidoking", "Clefairy", "Clefable",
    "Vulpix", "Ninetales", "Jigglypuff", "Wigglytuff", "Zubat", "Golbat",
    "Oddish", "Gloom", "Vileplume", "Paras", "Parasect", "Venonat",
    "Venomoth", "Diglett", "Dugtrio", "Meowth", "Persian", "Psyduck",
    "Golduck", "Mankey", "Primeape", "Growlithe", "Arcanine", "Poliwag",
    "Poliwhirl", "Poliwrath", "Abra", "Kadabra", "Alakazam", "Machop",
    "Machoke", "Machamp", "Bellsprout", "Weepinbell", "Victreebel",
    "Tentacool", "Tentacruel", "Geodude", "Graveler", "Golem", "Ponyta",
    "Rapidash", "Slowpoke", "Slowbro", "Magnemite", "Magneton", "Farfetch'd",
    "Doduo", "Dodrio", "Seel", "Dewgong", "Grimer", "Muk", "Shellder",
    "Cloyster", "Gastly", "Haunter", "Gengar", "Onix", "Drowzee", "Hypno",
    "Krabby", "Kingler", "Voltorb", "Electrode", "Exeggcute", "Exeggutor",
    "Cubone", "Marowak", "Hitmonlee", "Hitmonchan", "Lickitung", "Koffing",
    "Weezing", "Rhyhorn", "Rhydon", "Chansey", "Tangela", "Kangaskhan",
    "Horsea", "Seadra", "Goldeen", "Seaking", "Staryu", "Starmie",
    "Mr. Mime", "Scyther", "Jynx", "Electabuzz", "Magmar", "Pinsir",
    "Tauros", "Magikarp", "Gyarados", "Lapras", "Ditto", "Eevee",
    "Vaporeon", "Jolteon", "Flareon", "Porygon", "Omanyte", "Omastar",
    "Kabuto", "Kabutops", "Aerodactyl", "Snorlax", "Articuno", "Zapdos",
    "Moltres", "Dratini", "Dragonair", "Dragonite", "Mewtwo", "Mew"
]

# -----------------------------
# Object-based encounter pools
# -----------------------------

OBJECT_TO_POKEMON = {

    # Technology
    "keyboard": ["Porygon", "Magnemite", "Magneton", "Voltorb", "Electrode"],
    "cell phone": ["Porygon", "Pikachu", "Raichu", "Voltorb"],
    "light bulb": ["Porygon", "Pikachu", "Raichu", "Voltorb"],
    "mouse": ["Rattata", "Raticate", "Pikachu", "Raichu"],
    "tv": ["Porygon", "Hypno", "Magnemite", "Magneton"],
    "remote": ["Porygon", "Voltorb", "Electrode"],
    "laptop": ["Porygon", "Magnemite", "Ditto"],

    # Books / Knowledge
    "book": ["Abra", "Kadabra", "Alakazam", "Hypno", "Mr. Mime"],
    "clock": ["Drowzee", "Hypno", "Slowpoke"],

    # Plants / Nature
    "plant": ["Bulbasaur", "Ivysaur", "Venusaur", "Oddish", "Gloom",
              "Vileplume", "Bellsprout", "Weepinbell",
              "Victreebel", "Tangela", "Paras", "Parasect"],

    # Fruit
    "banana": ["Mankey", "Primeape", "Exeggcute", "Exeggutor"],
    "apple": ["Paras", "Exeggcute", "Oddish", "Bulbasaur"],
    "orange": ["Charmander", "Charmeleon", "Vulpix",
               "Ninetales", "Growlithe", "Arcanine", "Magmar"],

    # Containers
    "cup": ["Squirtle", "Wartortle", "Poliwag", "Poliwhirl",
            "Psyduck", "Golduck", "Staryu"],
    "bottle": ["Lapras", "Horsea", "Seadra",
               "Vaporeon", "Squirtle"],

    # Furniture
    "chair": ["Snorlax", "Slowpoke", "Slowbro", "Chansey"],
    "couch": ["Snorlax", "Chansey", "Jigglypuff"],
    "bed": ["Snorlax", "Jigglypuff", "Clefairy"],

    # Bags
    "backpack": ["Cubone", "Marowak", "Kangaskhan", "Snorlax"],

    # Animals
    "bird": ["Pidgey", "Pidgeotto", "Pidgeot",
             "Spearow", "Fearow", "Farfetch'd",
             "Doduo", "Dodrio"],
    "cat": ["Meowth", "Persian"],
    "dog": ["Growlithe", "Arcanine"],
    "horse": ["Ponyta", "Rapidash"],
    "sheep": ["Mareep"],   # if YOLO supports it
    "cow": ["Tauros", "Miltank"],
    "elephant": ["Phanpy"],

    # Fish / Water
    "fish": ["Magikarp", "Gyarados",
             "Goldeen", "Seaking",
             "Horsea", "Seadra",
             "Tentacool", "Tentacruel",
             "Shellder", "Cloyster"],

    # Sports
    "sports ball": ["Voltorb", "Electrode", "Jigglypuff"],
    "frisbee": ["Voltorb", "Electrode"],
    "baseball glove": ["Hitmonlee", "Hitmonchan"],

    # Tools
    "scissors": ["Scyther", "Pinsir", "Kabutops"],
    "knife": ["Kabutops", "Scyther"],

    # Kitchen
    "fork": ["Pinsir", "Kingler"],
    "spoon": ["Kadabra", "Alakazam"],
    "bowl": ["Shellder", "Cloyster"],
    "sandwich": ["Muk", "Grimer"],
    "pizza": ["Muk", "Grimer", "Koffing"],

    # Toys
    "teddy bear": ["Clefairy", "Jigglypuff", "Chansey"],

    # Transportation
    "car": ["Rapidash", "Arcanine"],
    "truck": ["Rhyhorn", "Rhydon"],
    "bus": ["Snorlax", "Lapras"],
    "bicycle": ["Dodrio", "Rapidash"],

    # Clothing
    "tie": ["Ekans", "Arbok"],
    "umbrella": ["Parasol-themed: Vileplume", "Victreebel"],
    "shoe": ["Hitmonlee", "Machop", "Machoke"],
    "hat": ["Mr. Mime", "Jynx"],

    # Food
    "cake": ["Chansey", "Clefairy", "Jigglypuff"],
    "donut": ["Jigglypuff", "Clefairy"],
    "hot dog": ["Ekans", "Arbok"],

    # Rocks / Ground
    "rock": ["Geodude", "Graveler", "Golem",
             "Onix", "Rhyhorn", "Rhydon",
             "Kabuto", "Omanyte"],

    # Generic fallback themes
    "person": ["Machop", "Machoke", "Machamp",
               "Hitmonlee", "Hitmonchan",
               "Jynx", "Mr. Mime"]
}

# -----------------------------
# Helper functions
# -----------------------------

def load_pokedex():
    if not os.path.exists(POKEDEX_FILE):
        return []

    with open(POKEDEX_FILE, "r") as file:
        return json.load(file)


def save_pokedex(pokedex):
    with open(POKEDEX_FILE, "w") as file:
        json.dump(pokedex, file, indent=4)


def generate_stats():
    return {
        "HP": random.randint(20, 100),
        "Attack": random.randint(20, 100),
        "Defense": random.randint(20, 100),
        "Sp. Atk": random.randint(20, 100),
        "Sp. Def": random.randint(20, 100),
        "Speed": random.randint(20, 100),
    }


def choose_rarity():
    roll = random.random()

    if roll < 0.01:
        return "Legendary"
    elif roll < 0.06:
        return "Epic"
    elif roll < 0.20:
        return "Rare"
    elif roll < 0.50:
        return "Uncommon"
    else:
        return "Common"


def create_encounter(object_name):
    if object_name in OBJECT_TO_POKEMON:
        pokemon = random.choice(OBJECT_TO_POKEMON[object_name])
    else:
        pokemon = random.choice(POKEMON_151)

    shiny = random.random() < 0.01

    return {
        "object": object_name,
        "pokemon": pokemon,
        "shiny": shiny,
        "rarity": choose_rarity(),
        "stats": generate_stats(),
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }


def detect_object(frame):
    results = model(frame, verbose=False)

    best_object = None
    best_confidence = 0

    h, w, _ = frame.shape

    frame_center_x = w // 2
    frame_center_y = h // 2

    for result in results:
        for box in result.boxes:

            cls = int(box.cls[0])
            confidence = float(box.conf[0])
            label = model.names[cls]

            # Ignore yourself
            if label == "person":
                continue

            # Require strong confidence
            MIN_CONFIDENCE = 0.60

            if confidence < MIN_CONFIDENCE:
                continue

            # Bounding box coordinates
            x1, y1, x2, y2 = box.xyxy[0]

            # Center of detected object
            box_center_x = int((x1 + x2) / 2)
            box_center_y = int((y1 + y2) / 2)

            # Scanner box dimensions
            SCAN_SIZE = 250

            scan_x1 = frame_center_x - SCAN_SIZE // 2
            scan_y1 = frame_center_y - SCAN_SIZE // 2

            scan_x2 = frame_center_x + SCAN_SIZE // 2
            scan_y2 = frame_center_y + SCAN_SIZE // 2

            # Ignore objects outside scanner box
            if not (
                scan_x1 <= box_center_x <= scan_x2
                and
                scan_y1 <= box_center_y <= scan_y2
            ):
                continue

            # Keep highest-confidence object
            if confidence > best_confidence:

                best_confidence = confidence
                best_object = label

    return best_object, best_confidence


def draw_text(frame, text, x, y, scale=1.0, color=(255, 255, 255), thickness=2):
    cv2.putText(
        frame,
        text,
        (x, y),
        cv2.FONT_HERSHEY_SIMPLEX,
        scale,
        (0, 0, 0),
        thickness + 3
    )

    cv2.putText(
        frame,
        text,
        (x, y),
        cv2.FONT_HERSHEY_SIMPLEX,
        scale,
        color,
        thickness
    )


def draw_encounter(frame, encounter, caught_count, seen_count):
    h, w, _ = frame.shape

    panel_x = 30
    panel_y = 30
    panel_w = w - 60
    panel_h = 280

    overlay = frame.copy()

    cv2.rectangle(
        overlay,
        (panel_x, panel_y),
        (panel_x + panel_w, panel_y + panel_h),
        (0, 0, 0),
        -1
    )

    cv2.addWeighted(overlay, 0.55, frame, 0.45, 0, frame)

    shiny_text = " SHINY" if encounter["shiny"] else ""

    title = f"Wild {encounter['pokemon']}{shiny_text} appeared!"

    if encounter["shiny"]:
        title_color = (0, 255, 255)
    else:
        title_color = (255, 255, 255)

    draw_text(frame, title, 50, 80, 1.2, title_color, 3)

    draw_text(
        frame,
        f"Detected object: {encounter['object']}",
        50,
        125,
        0.8,
        (255, 255, 255),
        2
    )

    draw_text(
        frame,
        f"Rarity: {encounter['rarity']}",
        50,
        165,
        0.8,
        (255, 255, 255),
        2
    )
    
    sprite = load_sprite(
    encounter["pokemon"],
    encounter["shiny"]
    )

    draw_sprite(
        frame,
        sprite,
        850,
        80
    )

    stats = encounter["stats"]

    stat_text_1 = f"HP {stats['HP']}  ATK {stats['Attack']}  DEF {stats['Defense']}"
    stat_text_2 = f"SPA {stats['Sp. Atk']}  SPD {stats['Sp. Def']}  SPE {stats['Speed']}"

    draw_text(frame, stat_text_1, 50, 210, 0.7, (255, 255, 255), 2)
    draw_text(frame, stat_text_2, 50, 245, 0.7, (255, 255, 255), 2)

    draw_text(
        frame,
        f"C = Capture   N = New Encounter   P = Pokedex Count: {caught_count}   Q = Quit",
        50,
        h - 40,
        0.7,
        (0, 255, 0),
        2
    )

    draw_text(
        frame,
        f"Seen: {seen_count}",
        50,
        25,
        0.7,
        (255,255,255),
        2
    )

    draw_text(
        frame,
        f"Caught: {caught_count}",
        200,
        25,
        0.7,
        (255,255,255),
        2
    )



def draw_pokedex_screen(
    frame,
    pokedex,
    selected_index
):

    h, w, _ = frame.shape

    overlay = frame.copy()

    cv2.rectangle(
        overlay,
        (20, 20),
        (w - 20, h - 20),
        (0, 0, 0),
        -1
    )

    cv2.addWeighted(
        overlay,
        0.8,
        frame,
        0.2,
        0,
        frame
    )

    draw_text(
        frame,
        "POKEDEX",
        50,
        60,
        1.2,
        (0,255,255),
        3
    )

    for i, pokemon in enumerate(pokedex):

        prefix = "> " if i == selected_index else "  "

        draw_text(
            frame,
            prefix + pokemon["pokemon"],
            50,
            120 + i * 30,
            0.7,
            (255,255,255),
            2
        )

    if len(pokedex) > 0:

        selected = pokedex[selected_index]

        sprite = load_sprite(
            selected["pokemon"],
            selected["shiny"]
        )

        draw_sprite(
            frame,
            sprite,
            700,
            100
        )

        shiny_text = " SHINY" if selected["shiny"] else ""

        draw_text(
            frame,
            f"Pokemon: {selected['pokemon']}{shiny_text}",
            500,
            120,
            0.8,
            (0,255,255) if selected["shiny"] else (255,255,255),
            2
        )

        draw_text(
            frame,
            f"Rarity: {selected['rarity']}",
            500,
            160,
            0.7,
            (255,255,255),
            2
        )

        stats = selected["stats"]

        draw_text(
            frame,
            f"HP: {stats['HP']}",
            500,
            210,
            0.7,
            (255,255,255),
            2
        )

        draw_text(
            frame,
            f"ATK: {stats['Attack']}",
            500,
            240,
            0.7,
            (255,255,255),
            2
        )

        draw_text(
            frame,
            f"DEF: {stats['Defense']}",
            500,
            270,
            0.7,
            (255,255,255),
            2
        )

    draw_text(
        frame,
        "UP/DOWN = Select   R = Release   P = Return",
        50,
        h - 40,
        0.7,
        (0,255,0),
        2
    )




def load_sprite(
    pokemon_name,
    shiny=False
):

    if shiny:

        path = (
            f"shiny_sprites/"
            f"{pokemon_name}.png"
        )

    else:

        path = (
            f"sprites/"
            f"{pokemon_name}.png"
        )

    if os.path.exists(path):

        return cv2.imread(
            path,
            cv2.IMREAD_UNCHANGED
        )

    return None



def draw_sprite(
    frame,
    sprite,
    x,
    y
):

    if sprite is None:
        return

    sprite = cv2.resize(
        sprite,
        (384, 384)
    )

    h, w = sprite.shape[:2]

    if y + h > frame.shape[0]:
        return

    if x + w > frame.shape[1]:
        return

    roi = frame[y:y+h, x:x+w]

    if sprite.shape[2] == 4:

        alpha = sprite[:, :, 3] / 255.0

        for c in range(3):

            roi[:, :, c] = (
                alpha * sprite[:, :, c]
                + (1 - alpha) * roi[:, :, c]
            )

    else:

        roi[:] = sprite[:, :, :3]


# -----------------------------
# Main program
# -----------------------------

def main():
    cap = cv2.VideoCapture(0)

    pokedex = load_pokedex()
    seen_pokemon = set()

    current_object = None
    last_object = None
    current_encounter = None

    game_mode = "capture"
    selected_index = 0

    object_counter = {}
    REQUIRED_FRAMES = 15

    print("Pokedex Vision started.")
    print("Hold up an object.")
    print("C = Capture")
    print("N = New encounter")
    print("Q = Quit")

    while True:
        ret, frame = cap.read()

        if not ret:
            break

        frame = cv2.flip(frame, 1)
        h, w, _ = frame.shape

        box_size = 500

        x1 = w//2 - box_size//2
        y1 = h//2 - box_size//2

        x2 = w//2 + box_size//2
        y2 = h//2 + box_size//2

        if game_mode == "capture":
            cv2.rectangle(
                frame,
                (x1, y1),
                (x2, y2),
                (0,255,0),
                2
            )

        if game_mode == "capture":
            detected_object, confidence = detect_object(frame)

        else:
            detected_object = None
            confidence = 0

        if detected_object:
            object_counter.setdefault(
                detected_object,
                0
            )

            object_counter[detected_object] += 1

            if (
                object_counter[detected_object]
                >= REQUIRED_FRAMES
                and detected_object != last_object
            ):

                last_object = detected_object

                current_object = detected_object

                current_encounter = create_encounter(
                    current_object
                )

                # Add Pokémon to "seen" list
                seen_pokemon.add(
                    current_encounter["pokemon"]
                )

                print(
                    f"{current_object} -> " f"{current_encounter['pokemon']}"
                )

        if game_mode == "capture":
            if current_encounter:
                draw_encounter(
                    frame,
                    current_encounter,
                    len(pokedex),
                    len(seen_pokemon)
                )
        elif game_mode == "pokedex":

            draw_pokedex_screen(
                frame,
                pokedex,
                selected_index
            )
        
        if game_mode == "capture":
            draw_text(
                frame,
                f"Confidence: {confidence:.2f}",
                50,
                320,
                0.8,
                (0,255,0),
                2
            )
        cv2.imshow("Pokedex Vision", frame)

        key = cv2.waitKeyEx(1)
        if key != -1:
            print("key =", key)

        if (key == ord("c") and current_encounter and game_mode == "capture"):
            pokedex.append(current_encounter)
            save_pokedex(pokedex)
            print(f"Captured {current_encounter['pokemon']}!")
            current_encounter = create_encounter(current_object)
            seen_pokemon.add(current_encounter["pokemon"])

        if (key == ord("n") and current_object and game_mode == "capture"):
            current_encounter = create_encounter(current_object)
            seen_pokemon.add(current_encounter["pokemon"])
            print(f"New encounter: {current_encounter['pokemon']}")
        

        if key == ord("p"):
            if game_mode == "capture":
                game_mode = "pokedex"
            else:
                game_mode = "capture"


        if game_mode == "pokedex":

            if key == 63232:
                selected_index -= 1

            if key == 63233:
                selected_index += 1

            # Keep selection within valid range
            if len(pokedex) > 0:

                selected_index = max(
                    0,
                    min(
                        selected_index,
                        len(pokedex) - 1
                    )
                )

            else:

                selected_index = 0

            # Release selected Pokémon
            if (
                key == ord("r")
                and len(pokedex) > 0
            ):

                released = pokedex.pop(
                    selected_index
                )

                save_pokedex(
                    pokedex
                )

                print(
                    f"Released {released['pokemon']}"
                )

                # Re-adjust selection after removal
                if len(pokedex) > 0:

                    selected_index = max(
                        0,
                        min(
                            selected_index,
                            len(pokedex) - 1
                        )
                    )

                else:

                    selected_index = 0



        if key == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()