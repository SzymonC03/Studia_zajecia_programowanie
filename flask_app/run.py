from flask import Flask
from flask_restful import Api, Resource
from flask_app.plik import detektor
import os

app = Flask(__name__)

api = Api(app)


class Detektor(Resource):
    def get(self, filename):
        return {"liczba ludzi": detektor(f"{os.getcwd()}/{filename}")}


api.add_resource(Detektor, "/detektor/<path:filename>")

if __name__ == "__main__":
    app.run(debug=True)
