import unittest
from unittest.mock import patch

import tmdb_client


class LanguageTest(unittest.TestCase):

    def assert_asks_in_spanish(self, call):
        with patch("tmdb_client.httpx.get") as get:
            call()
        self.assertEqual(get.call_args.kwargs.get("params", {}).get("language"), "es-MX")

    def test_popular_movies(self):
        self.assert_asks_in_spanish(tmdb_client.get_popular_movies)

    def test_movie_detail(self):
        self.assert_asks_in_spanish(lambda: tmdb_client.get_movie_detail(27205))

    # Con el mapa ya en memoria no habría petición que comprobar.
    @patch("tmdb_client._genre_cache", None)
    def test_genre_map(self):
        self.assert_asks_in_spanish(tmdb_client.get_genre_map)