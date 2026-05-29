import json
import os
import time
import uuid
import zipfile
import traceback

from flask import current_app

from .base import BaseProcessor


class StandardProcessor(BaseProcessor):
    @property
    def stages(self):
        return [
            'Validating order data',
            'Parsing GeoJSON',
            'Converting GeoJSON to SHP',
            'Running model inference',
            'Packaging result files',
        ]

    def process(self, order):
        from app import db

        try:
            upload_root = current_app.config.get('UPLOAD_FOLDER')
            order_results_dir = os.path.join(upload_root, 'order_results')
            os.makedirs(order_results_dir, exist_ok=True)

            order_id = order.id
            result_dir = os.path.join(order_results_dir, f'order_{order_id}')
            os.makedirs(result_dir, exist_ok=True)

            order.status = 'processing'
            order.processing_steps = json.dumps([], ensure_ascii=False)
            db.session.commit()

            # Stage 1: Validate order data
            self.update_stage(order, 0, 'Checking order parameters')
            time.sleep(1)
            geojson_str = order.roi_geojson
            if not geojson_str:
                self.fail_order(order, 'No GeoJSON data in order')
                return
            try:
                geojson = json.loads(geojson_str)
            except (json.JSONDecodeError, TypeError):
                self.fail_order(order, 'Invalid GeoJSON format')
                return

            # Stage 2: Parse GeoJSON
            self.update_stage(order, 1, 'Extracting geometry features')
            time.sleep(2)

            geojson_path = os.path.join(result_dir, 'roi.geojson')
            with open(geojson_path, 'w', encoding='utf-8') as f:
                json.dump(geojson, f, ensure_ascii=False, indent=2)

            # Stage 3: Convert GeoJSON to SHP
            self.update_stage(order, 2, 'Converting coordinate system and writing shapefile')
            time.sleep(2)
            self._geojson_to_shp(geojson, result_dir)

            # Stage 4: Simulate model inference
            self.update_stage(order, 3, 'Running remote sensing model on ROI area')
            time.sleep(3)

            # Stage 5: Package results
            self.update_stage(order, 4, 'Creating downloadable archive')
            zip_name = f'order_{order_id}_{uuid.uuid4().hex[:8]}.zip'
            zip_path = os.path.join(order_results_dir, zip_name)
            with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zf:
                for root, dirs, files in os.walk(result_dir):
                    for file in files:
                        zf.write(os.path.join(root, file), arcname=file)

            import shutil
            shutil.rmtree(result_dir, ignore_errors=True)

            order.status = 'completed'
            order.processing_stage = 'Completed'
            order.processing_progress = 100
            order.result_zip_path = f'order_results/{zip_name}'
            order.result_zip_name = f'processing-result-order-{order_id}.zip'
            db.session.commit()

        except Exception as e:
            print(f'[Processor] Order #{order.id} failed: {e}')
            traceback.print_exc()
            try:
                self.fail_order(order, str(e))
            except Exception:
                pass

    def _geojson_to_shp(self, geojson, output_dir):
        try:
            import shapefile
        except ImportError:
            print('[Processor] pyshp not installed, skipping SHP conversion')
            return

        shp_path = os.path.join(output_dir, 'roi')
        features = geojson.get('features', [])
        geom_type = geojson.get('type', 'FeatureCollection')

        if geom_type == 'Feature':
            features = [geojson]

        if not features or not isinstance(features, list):
            features = [geojson] if isinstance(geojson, dict) else []
        if not features:
            raise ValueError('No features found in GeoJSON')

        first_geom = features[0].get('geometry', {}) if features else {}
        geom_kind = (first_geom.get('type') or '').lower()

        if 'polygon' in geom_kind or 'multipolygon' in geom_kind:
            shp_type = shapefile.POLYGON
        elif 'linestring' in geom_kind or 'multilinestring' in geom_kind:
            shp_type = shapefile.POLYLINE
        elif 'point' in geom_kind or 'multipoint' in geom_kind:
            shp_type = shapefile.POINT
        else:
            shp_type = shapefile.POLYGON

        properties_keys = set()
        for feat in features:
            props = feat.get('properties', {}) or {}
            if isinstance(props, dict):
                properties_keys.update(props.keys())

        w = shapefile.Writer(shp_path, shapeType=shp_type)
        properties_keys = properties_keys or {'id'}
        for key in sorted(properties_keys):
            w.field(key, 'C', 254)

        for feat in features:
            geom = feat.get('geometry', {})
            if not geom or not isinstance(geom, dict):
                continue
            coords = geom.get('coordinates', [])
            if not coords:
                continue

            geom_type_feat = (geom.get('type') or '').lower()

            if shp_type == shapefile.POLYGON:
                if 'multipolygon' in geom_type_feat:
                    for polygon_rings in coords:
                        if polygon_rings and isinstance(polygon_rings, list) and len(polygon_rings) > 0:
                            ring = [[float(pt[0]), float(pt[1])] for pt in polygon_rings[0]]
                            w.poly([ring])
                else:
                    if coords and isinstance(coords, list) and len(coords) > 0:
                        ring = [[float(pt[0]), float(pt[1])] for pt in coords[0]]
                        w.poly([ring])
            elif shp_type == shapefile.POLYLINE:
                if 'multilinestring' in geom_type_feat:
                    for line in coords:
                        w.line([[[float(pt[0]), float(pt[1])] for pt in line]])
                else:
                    line = [[float(pt[0]), float(pt[1])] for pt in coords]
                    w.line([line])
            elif shp_type == shapefile.POINT:
                if 'multipoint' in geom_type_feat:
                    for pt in coords:
                        w.point(float(pt[0]), float(pt[1]))
                else:
                    w.point(float(coords[0]), float(coords[1]))

            props = feat.get('properties', {}) or {}
            w.record(*[str(props.get(k, '') if isinstance(props, dict) else '') for k in sorted(properties_keys)])

        w.close()
