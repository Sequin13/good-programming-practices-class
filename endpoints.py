from flask import jsonify, Flask
from flask_restful import Resource, Api

from models.links import get_links_from_db
from models.movies import get_movies_from_db
from models.ratings import get_ratings_from_db
from models.tags import get_tags_from_db

app = Flask(__name__)
api = Api(app)


class HelloWorld(Resource):
    def get(self):
        return {'hello': 'world'}


class MoviesEndpoint(Resource):
    def get(self):
        movies = get_movies_from_db()
        return jsonify([m.to_dict() for m in movies])


class RatingsEndpoint(Resource):
    def get(self):
        ratings = get_ratings_from_db()
        return jsonify([r.to_dict() for r in ratings])


class TagsEndpoint(Resource):
    def get(self):
        tags = get_tags_from_db()
        return jsonify([t.to_dict() for t in tags])


class LinksEndpoint(Resource):
    def get(self):
        links = get_links_from_db()
        return jsonify([l.to_dict() for l in links])


api.add_resource(MoviesEndpoint, '/movies')
api.add_resource(RatingsEndpoint, '/ratings')
api.add_resource(TagsEndpoint, '/tags')
api.add_resource(LinksEndpoint, '/links')   # 🔥 POPRAWIONE
api.add_resource(HelloWorld, '/')

if __name__ == '__main__':
    app.run(debug=True)
