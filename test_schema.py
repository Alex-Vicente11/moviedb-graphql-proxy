import unittest
from unittest.mock import patch

from schema import schema


def tmdb_movie(movie_id, poster_path):
    """Película con el formato de /movie/popular de TMDB."""
    return {
        "id": movie_id,
        "title": f"Película {movie_id}",
        "overview": "Sinopsis",
        "poster_path": poster_path,
        "backdrop_path": None,
        "release_date": "2026-01-01",
        "vote_average": 7.5,
        "vote_count": 100,
        "popularity": 50.0,
        "genre_ids": [],
    }


class PopularMoviesTest(unittest.TestCase):

    # Con posterPath obligatorio, un solo null anulaba la respuesta completa.
    @patch("schema.get_popular_movies")
    def test_a_movie_without_poster_does_not_discard_the_others(self, get_popular_movies):
        get_popular_movies.return_value = [tmdb_movie(1, "/poster.jpg"), tmdb_movie(2, None)]

        result = schema.execute_sync("{ popularMovies { id posterPath } }")

        self.assertIsNone(result.errors)
        self.assertEqual(
            result.data["popularMovies"],
            [{"id": 1, "posterPath": "/poster.jpg"}, {"id": 2, "posterPath": None}],
        )


if __name__ == "__main__":
    unittest.main()