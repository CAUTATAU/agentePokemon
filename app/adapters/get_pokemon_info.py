from dotenv import load_dotenv
import os
load_dotenv()
import requests


baseUrl = os.getenv("BASE_URL")
baseUrlSpecies = os.getenv("BASE_URL_SPECIES")
class PokemonInfo():
    def __init__(self):
        self.baseUrl = baseUrl
        self.baseUrlSpecies = baseUrlSpecies



    def get_pokemon_info(self, pokemon_name: str) -> dict:
        try:
            url = f"{self.baseUrl}{pokemon_name.lower()}"
            response = requests.get(url, timeout=15)

            if response.status_code != 200:
                return {"ok": False, "error": "Pokemon not found."}

            data = response.json()

            species_url = data.get("species", {}).get("url")
            description = None
            if species_url:
                specie_resp = requests.get(species_url, timeout=15)
                if specie_resp.status_code == 200:
                    description = self.__get_pokemon_species_info(specie_resp.json())

            abilities = [a["ability"]["name"] for a in data.get("abilities", [])]
            types = [t["type"]["name"] for t in data.get("types", [])]

            return {
                "ok": True,
                "name": data.get("name"),
                "height": data.get("height"),
                "weight": data.get("weight"),
                "sprite": (data.get("sprites") or {}).get("front_default"),
                "cry": (data.get("cries") or {}).get("latest"),
                "abilities": abilities,
                "types": types,
                "description": description,
            }

        except requests.RequestException as e:
            return {"ok": False, "error": f"HTTP error: {e}"}
        except Exception as e:
            return {"ok": False, "error": f"Unexpected error: {e}"}
        

    def __get_pokemon_species_info(self, pokemonData: dict) -> str | None:
        entries = pokemonData.get("flavor_text_entries", [])
        #formatando texto
        def normalize(text: str) -> str:
            return text.replace("\n", " ").replace("\f", " ").strip()

        for entry in entries:
            if entry.get("language", {}).get("name") == "pt-br":
                return normalize(entry.get("flavor_text", ""))
        #Fallback para ingles caso nao tenha pt-br
        for entry in entries:
            if entry.get("language", {}).get("name") == "en":
                return normalize(entry.get("flavor_text", ""))

        return None