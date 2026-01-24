<script setup>
import { ref, onMounted, watch } from 'vue';
import { useI18n } from 'vue-i18n';
import { useEcomStore } from '@/stores/apps/eCommerce/eCommerce';
import { useRoute } from 'vue-router';

const store = useEcomStore();
const route = useRoute();
const markdownContent = ref('');
const { locale } = useI18n();

// 定义加载 Markdown 的函数
async function loadMarkdown(productId, language) {
    const timeoutPromise = new Promise((_, reject) =>
        setTimeout(() => reject(new Error('加载超时')), 5000)
    );
    try {
        const MarkdownPath = await Promise.race([
            store.getMarkdownPathById(productId),
            timeoutPromise
        ]);
        const languageSuffix = language === 'en' ? '.en.md' : '.zh.md';
        const initialMarkdownPath = MarkdownPath + languageSuffix;
        console.log(initialMarkdownPath, '260124-2');

        if (initialMarkdownPath) {
            await store.loadMarkdownContent(initialMarkdownPath);
            markdownContent.value = store.selectedProductDetails;
        }
    } catch (error) {
        console.error('加载错误:', error);
    }
}

// 监听产品 ID 的变化
watch([() => store.CurrentProductID || route.params.id, () => locale.value], ([newId, newLocale], [oldId, oldLocale]) => {
    // 如果产品 ID 改变或语言改变，则重新加载 Markdown
    if (newId !== oldId || newLocale !== oldLocale) {
        loadMarkdown(newId, newLocale);
    }
}, { immediate: true });


// 组件挂载时执行
onMounted(() => {
    if (store.CurrentProductID) {
        loadMarkdown(store.CurrentProductID, locale.value);
    } else if (route.params.id) {
        // 如果通过路由参数有产品 ID，也进行加载
        loadMarkdown(route.params.id, locale.value);
    }
});
</script>

<template>
    <v-row justify="center">
        <v-col cols="12" lg="8">
            <v-card class="mx-auto" flat>
                <v-card-text>
                    <div>
                        <v-md-preview :text="markdownContent"></v-md-preview>
                    </div>
                </v-card-text>
            </v-card>
        </v-col>
    </v-row>
</template>
