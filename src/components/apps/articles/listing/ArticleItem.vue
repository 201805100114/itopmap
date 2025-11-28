<script setup lang="ts">
import { ref , defineEmits} from 'vue';
import { useEartStore } from '@/stores/apps/eArticles';

const props = defineProps({
    image: String,
    title: String,
    desc: String,
    created: Date,
    rating: Number,
    visitors: Number,
    goto: Number || String || Object || Array
});

const rate = ref(props.rating);
const store = useEartStore();

</script>

<template>
    <v-card variant="outlined" class="hover rounded-lg withbg" elevation="0">
        <router-link :to="`/articles/content/${goto}`" class="router-link-active">
            <!-- 图片容器 -->
            <v-img 
                alt="article" 
                :src="image" 
                cover
                class="mx-auto"
                max-height="200"
                aspect-ratio="1.6"
            ></v-img>

            <v-card-item class="pt-4">
                <!-- 标题 -->
                <v-card-title class="text-h5 font-weight-bold mb-2 px-0">
                    {{ title }}
                </v-card-title>

                <!-- 元信息 -->
                <div class="d-flex align-center text-caption text-medium-emphasis mb-3">
                    <v-icon small class="me-1">mdi-calendar</v-icon>
                    {{ new Date(created).toLocaleDateString() }}
                </div>

                <!-- 摘要 -->
                <v-card-text class="text-body-2 px-0 pb-0 text-secondary">
                    <p class="mb-0 line-clamp-3">
                        {{ desc }}
                    </p>
                </v-card-text>
            </v-card-item>

            <!-- 底部统计 -->
            <v-card-actions class="px-4 pb-3 pt-0">
                <div class="d-flex align-center text-medium-emphasis">
                    <v-icon small class="me-1">mdi-eye</v-icon>
                    <span class="text-caption">{{ visitors }} 阅读</span>
                </div>
                <v-spacer></v-spacer>
                <div class="d-flex align-center">
                    <v-rating 
                        color="amber" 
                        density="compact"
                        size="small"
                        :model-value="rating"
                        readonly
                        half-increments
                    ></v-rating>
                </div>
            </v-card-actions>
        </router-link>
    </v-card>
</template>

<style scoped>
.hover {
    transition: all 0.3s ease;
    &:hover {
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
        transform: translateY(-2px);
    }
}

.line-clamp-3 {
    display: -webkit-box;
    -webkit-line-clamp: 3;
    -webkit-box-orient: vertical;
    overflow: hidden;
}

.text-secondary {
    color: rgba(0, 0, 0, 0.7);
}
</style>
