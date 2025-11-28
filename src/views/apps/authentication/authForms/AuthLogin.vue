<script lang="ts">
import {
    defineComponent,
    getCurrentInstance,
    ref,
    onMounted,
    nextTick
} from "vue";

export default defineComponent({
    setup() {
        const instance = getCurrentInstance();
        const signinUrl = ref("");
        const width = "100%";
        const height = "500px";
        const iframeRef = ref<HTMLIFrameElement | null>(null);
        const firstLoad = ref(true);

        onMounted(() => {
            if (instance && instance.proxy) {
                const proxy = instance.proxy as any;
                signinUrl.value = proxy.getSigninUrl();
            }
        });

        const handleIFrameLoad = () => {
            if (firstLoad.value) {
                firstLoad.value = false;
                return;
            }
            nextTick(() => {
                if (iframeRef.value) {
                    const newUrl = iframeRef.value.contentWindow!.location.href;
                    if (newUrl !== signinUrl.value) {
                        window.open(newUrl);
                    }
                }
            });
        };
        return {
            signinUrl,
            width,
            height,
            iframeRef,
            handleIFrameLoad
        };
    },
});
</script>

<template>
<v-row>
    <v-col class="d-flex align-center">
        <!-- chatgpt -->
        <iframe ref="iframeRef" :src="signinUrl" width="100%" :height="height" style="border-radius: 20px" frameborder="0" scrolling="auto" @load="handleIFrameLoad" loading="lazy"></iframe>
    </v-col>
</v-row>
</template>

<style lang="scss">
.custom-devider {
    border-color: rgba(0, 0, 0, 0.08) !important;
}

.googleBtn {
    border-color: rgba(0, 0, 0, 0.08);
    margin: 30px 0 20px 0;
}

.outlinedInput .v-field {
    border: 1px solid rgba(0, 0, 0, 0.08);
    box-shadow: none;
}

.orbtn {
    padding: 2px 40px;
    border-color: rgba(0, 0, 0, 0.08);
    margin: 20px 15px;
}

.pwdInput {
    position: relative;

    .v-input__append {
        position: absolute;
        right: 10px;
    }
}

.loginForm {
    .v-text-field .v-field--active input {
        font-weight: 500;
    }
}
</style>
