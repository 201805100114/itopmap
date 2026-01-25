<template>
    <form>
        <fieldset>
            <label for="checkbox">Draw Mode Enabled</label>
            <input type="checkbox" id="checkbox" v-model="drawEnable" />
        </fieldset>
        <fieldset>
            <label for="type">Geometry Type</label>
            <select id="type" class="select-default" v-model="drawType">
                <option value="Point">Point</option>
                <option value="LineString">LineString</option>
                <option value="Polygon">Polygon</option>
                <option value="Circle">Circle</option>
            </select>
        </fieldset>
    </form>
    <ol-map style="height: calc(100vh - 110px)" :loadTilesWhileAnimating="true" :loadTilesWhileInteracting="true">
        <ol-view ref="view" :center="center" :rotation="rotation" :zoom="zoom" :projection="projection"
            @change:center="centerChanged" @change:resolution="resolutionChanged" @change:rotation="rotationChanged" />
        <ol-tile-layer title="OSM">
            <ol-source-osm />
        </ol-tile-layer>
        <ol-tile-layer ref="jawgLayer" title="JAWG">
            <ol-source-xyz crossOrigin="anonymous"
                url="https://c.tile.jawg.io/jawg-dark/{z}/{x}/{y}.png?access-token=87PWIbRaZAGNmYDjlYsLkeTVJpQeCfl2Y61mcHopxXqSdxXExoTLEv7dwqBwSWuJ" />
        </ol-tile-layer>



        <ol-layer-group ref="layerGroup" title="Stadia Maps">
            <ol-tile-layer title="Stamen Watercolor">
                <ol-source-stadia-maps layer="stamen_watercolor" />
            </ol-tile-layer>
            <ol-tile-layer title="Stamen Terrain Labels">
                <ol-source-stadia-maps layer="stamen_terrain_labels" />
            </ol-tile-layer>
        </ol-layer-group>

        <ol-vector-layer :zIndex="100">
            <ol-source-vector :projection="projection">
                <ol-interaction-draw v-if="drawEnable" :type="drawType" @drawend="drawend" @drawstart="drawstart">
                    <ol-style>
                        <ol-style-stroke color="blue" :width="2"></ol-style-stroke>
                        <ol-style-fill color="rgba(255, 255, 0, 0.4)"></ol-style-fill>
                        <ol-style-circle :radius="5">
                            <ol-style-fill color="#00dd11" />
                            <ol-style-stroke color="blue" :width="2" />
                        </ol-style-circle>
                    </ol-style>
                </ol-interaction-draw>
            </ol-source-vector>

            <ol-style>
                <ol-style-stroke color="red" :width="2"></ol-style-stroke>
                <ol-style-fill color="rgba(255,255,255,0.1)"></ol-style-fill>
                <ol-style-circle :radius="7">
                    <ol-style-fill color="red"></ol-style-fill>
                </ol-style-circle>
            </ol-style>
        </ol-vector-layer>

        <ol-rotate-control></ol-rotate-control>
        <ol-interaction-link />

        <ol-layer-switcher-control v-if="layerList.length > 0" />
    </ol-map>
</template>

<script setup lang="ts">
import { ref, onMounted } from "vue";

const center = ref([40, 40]);
const projection = ref("EPSG:4326");
const zoom = ref(8);
const rotation = ref(0);

const currentCenter = ref(center.value);
const currentZoom = ref(zoom.value);
const currentRotation = ref(rotation.value);
const currentResolution = ref(0);
const jawgLayer = ref(null);
const layerGroup = ref(null);
const layerList = ref([]);
const drawEnable = ref(true);
const drawType = ref("Polygon");
const drawstart = (event) => {
    console.log(event);
};

const drawend = (event) => {
    console.log(event);
};
function resolutionChanged(event) {
    currentResolution.value = event.target.getResolution();
    currentZoom.value = event.target.getZoom();
}
function centerChanged(event) {
    currentCenter.value = event.target.getCenter();
}
function rotationChanged(event) {
    currentRotation.value = event.target.getRotation();
}

onMounted(() => {
    layerList.value.push(jawgLayer.value.tileLayer);
    layerList.value.push(layerGroup.value.layerGroup);
})
</script>

<style scoped>
.ol-map {
    position: relative;
}

.ol-map-loading:after {
    content: "";
    box-sizing: border-box;
    position: absolute;
    top: 50%;
    left: 50%;
    width: 80px;
    height: 80px;
    margin-top: -40px;
    margin-left: -40px;
    border-radius: 50%;
    border: 5px solid rgba(180, 180, 180, 0.6);
    border-top-color: var(--vp-c-brand-1);
    animation: spinner 0.6s linear infinite;
}

@keyframes spinner {
    to {
        transform: rotate(360deg);
    }
}
</style>