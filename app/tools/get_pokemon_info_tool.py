from strands.tools import tool
from app.adapters.get_pokemon_info import PokemonInfo

pokemon_info_adapter = PokemonInfo()
@tool(
    name="get_pokemon_info_tool",
    description="Use esta ferramenta para obter informações detalhadas sobre um Pokémon específico, incluindo nome, altura, peso, sprite, som (cry), habilidades, tipos e descrição."
)
def get_pokemon_info_tool(pokemon_name: str) -> dict:
    """Use para buscar dados oficiais do Pokémon. Não invente dados quando ok=false."""
    return pokemon_info_adapter.get_pokemon_info(pokemon_name)