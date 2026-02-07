from flask_restful import Resource
from api.models import MapSource


class MapSources(Resource):
    def get(self):
        sources = MapSource.query.order_by(MapSource.id.asc()).all()
        data = {source.source_key: source.to_dict() for source in sources}
        return {'status': 'ok', 'data': data}
