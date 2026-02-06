from flask_restful import Resource

MAP_SOURCES = {
    'landcover1': {
        'leftLayerSourceName': 'Order:01_origin',
        'rightLayerSourceName': 'Order:01_result',
        'displayExtent': [103.99997502565384, 30.63120648264885, 104.03923586010933, 30.666814148426056],
    },
    'landcover2': {
        'leftLayerSourceName': 'Order:02_origin',
        'rightLayerSourceName': 'Order:02_result',
        'displayExtent': [104.000000, 30.416000, 104.125000, 30.500000],
    },
    'landcover3': {
        'leftLayerSourceName': 'Order:03_origin',
        'rightLayerSourceName': 'Order:03_result',
        'displayExtent': [116.4512586593628, 39.8638379573822, 116.47271633148193, 39.88529562950134],
    },
    'landcover4': {
        'leftLayerSourceName': 'Order:04_origin',
        'rightLayerSourceName': 'Order:04_result',
        'displayExtent': [104.44290161132812, 31.537628173828125, 104.56649780273438, 31.680450439453125],
    },
    'landcover5': {
        'leftLayerSourceName': 'Order:05_origin',
        'rightLayerSourceName': 'Order:05_result',
        'displayExtent': [105.828031125696, 29.87627039999999, 105.93544072569601, 29.9706984],
    },
    'landcover9': {
        'leftLayerSourceName': 'Order:09_origin',
        'rightLayerSourceName': 'Order:09_result',
        'displayExtent': [120.472014, 30.594255, 120.493325, 30.612688],
    },
    'landcover10': {
        'leftLayerSourceName': 'Order:10_origin',
        'rightLayerSourceName': 'Order:10_result',
        'displayExtent': [101.519029, 25.346247, 101.525773, 25.338679],
    },
    'landcover11': {
        'leftLayerSourceName': 'Order:11_origin',
        'rightLayerSourceName': 'Order:11_result',
        'displayExtent': [104.04708894019791, 30.67212841269444, 104.13360753793664, 30.72788053395538],
    },
}

class MapSources(Resource):
    def get(self):
        return {'status': 'ok', 'data': MAP_SOURCES}
