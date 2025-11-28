<script setup lang="ts">
import { ref, onMounted, onUnmounted, nextTick, defineProps, watch } from 'vue';

const props = defineProps({
    previewRef: null
});

const preview = ref<HTMLElement | null>(null);
const titles = ref<{ title: string; indent: number; lineIndex: string | null }[]>([]);
const currentIndex = ref(0);
const activetab = ref(0);

const getMarkdownTitles = async () => {
    await nextTick();
    const anchors = preview.value?.querySelectorAll("h1,h2,h3,h4,h5,h6") || [];
    // @ts-ignore
    const titlesArray = Array.from(anchors).filter((title) => !!title.innerText.trim());

    if (!titlesArray.length) {
        return [];
    }

    const hTags = Array.from(new Set(titlesArray.map((title) => title.tagName))).sort();
    const extractedTitles = titlesArray.map((el) => ({
        // @ts-ignore
        title: el.innerText,
        lineIndex: el.getAttribute("data-v-md-line"),
        indent: hTags.indexOf(el.tagName),
    }));

    return extractedTitles;
};

const fetchMarkdownTitles = async () => {
    titles.value = await getMarkdownTitles();
};

const eventHandler = () => { console.log('Scroll event triggered!') };

onMounted(() => {
    watch(() => props.previewRef, (newPreviewRef) => {
        if (newPreviewRef !== null) {
            preview.value = newPreviewRef;
            fetchMarkdownTitles();
        }
    }, { immediate: true });

    const scrollContainer = document.querySelector('.markdown-body');
    if (scrollContainer) {
        document.addEventListener('scroll', readerScroll, true);
    }
});

onUnmounted(() => {
    document.removeEventListener('scroll', readerScroll, true);
});

const readerScroll = () => {
    const headings = preview.value?.querySelectorAll("h1,h2,h3,h4,h5,h6") || [];
    const titlesArray = Array.from(headings).map((title) => ({
        // @ts-ignore
        title: title.innerText,
        lineIndex: title.getAttribute("data-v-md-line"),
        indent: Array.from(title.parentNode!.children).indexOf(title),
    }));

    let currentHeading = null;
    for (let i = 0; i < headings.length; i++) {
        const heading = headings[i];
        const rect = heading.getBoundingClientRect();
        const scrollContainer = document.querySelector('.v-md-editor-preview');
        if (rect.top <= scrollContainer!.clientHeight / 2 && rect.bottom >= 0) {
            currentHeading = heading;
            break;
        }
    }

    if (currentHeading) {
        const lineIndex = currentHeading.getAttribute("data-v-md-line");
        const index = titlesArray.findIndex((anchor) => anchor.lineIndex === lineIndex);

        if (index !== -1 && currentIndex.value !== index) {
            currentIndex.value = index;
            updateActiveClass();
        }
    }
};

const updateActiveClass = () => {
    activetab.value = currentIndex.value;
};

const handleAnchorClick = async (anchor: { title: string; indent: number; lineIndex: string | null }, idx: number) => {
    await nextTick();
    const heading = preview.value?.querySelector(`[data-v-md-line="${anchor.lineIndex}"]`);
    if (heading) {
        window.scrollTo({
            // @ts-ignore
            top: heading.offsetTop + 110,
            behavior: 'smooth',
        });
        currentIndex.value = idx;
        updateActiveClass();
    }
};
</script>

<template>
    <div class="d-flex justify-center">
        <v-tabs v-model="activetab" color="primary" direction="vertical">
            <v-tab v-for="(anchor, index) in titles" :key="anchor.title" :class="currentIndex === index ? 'active' : ''"
                :style="{ paddingLeft: `${5 + anchor.indent * 15}px` }" @click="handleAnchorClick(anchor, index)"
                class="directory-tabs">
                <a>{{ anchor.title }}</a>
            </v-tab>
        </v-tabs>
    </div>
</template>