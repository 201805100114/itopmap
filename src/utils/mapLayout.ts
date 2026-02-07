import { ref, onMounted, onUnmounted, watch, nextTick } from 'vue';
import { debounce } from 'lodash-es';
import { useCustomizerStore } from '@/stores/customizer';

type LayoutOptions = {
  headerHeight?: number;
  footerHeight?: number;
  extraOffset?: number;
};

export function useMapLayout(options: LayoutOptions = {}) {
  const headerHeight = options.headerHeight ?? 64;
  const footerHeight = options.footerHeight ?? 48;
  const extraOffset = options.extraOffset ?? 2;
  const customizer = useCustomizerStore();

  const clientHeight = ref(0);
  const updateClientHeight = () => {
    clientHeight.value = window.innerHeight - headerHeight - footerHeight - extraOffset;
  };

  const handleResize = debounce(() => {
    updateClientHeight();
  }, 100);

  onMounted(() => {
    updateClientHeight();
    window.addEventListener('resize', handleResize);
  });

  onUnmounted(() => {
    window.removeEventListener('resize', handleResize);
    handleResize.cancel();
  });

  const watchLayout = (cb: () => void) => {
    const run = debounce(async () => {
      updateClientHeight();
      await nextTick();
      cb();
    }, 180);
    const stopMini = watch(() => customizer.mini_sidebar, run);
    const stopBoxed = watch(() => customizer.boxed, run);
    return () => {
      stopMini();
      stopBoxed();
      run.cancel();
    };
  };

  return {
    clientHeight,
    updateClientHeight,
    watchLayout
  };
}
