from dotenv import load_dotenv
from app.adapters.get_pokemon_info import PokemonInfo
load_dotenv()
pokemonInfo = PokemonInfo()
print(pokemonInfo.get_pokemon_info("pikachu"))