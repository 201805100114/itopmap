<script setup lang="ts">
import { ref ,} from 'vue';
import { useCustomizerStore } from '@/stores/customizer';
import { ChecksIcon } from 'vue-tabler-icons';

const customizer = useCustomizerStore();

const themeColors = ref([
  {
    name: 'PurpleTheme',
    bg: 'themeBluePurple'
  },
]);

const DarkthemeColors = ref([
  { name: 'DarkPurpleTheme',
    bg: 'themeDarkPurple' 
  },
]);


</script>

<template>
  <v-list>
   <v-item-group mandatory v-model="customizer.actTheme">
                  <v-item v-slot="{ isSelected, toggle }" v-for="theme in themeColors" :key="theme.name" :value="theme.name">
                    <v-avatar rounded="sm" :class="theme.bg" class="mr-2 cursor-pointer ma-2" size="40" @click="toggle">
                      <ChecksIcon color="white" v-if="isSelected" />
                    </v-avatar>
                    <span>{{ theme.name }}</span>
                  </v-item>
                </v-item-group>         
                <v-item-group mandatory v-model="customizer.actTheme">
                  <v-item v-slot="{ isSelected, toggle }" v-for="theme in DarkthemeColors" :key="theme.name" :value="theme.name">
                    <v-avatar rounded="sm" :class="theme.bg" class="mr-2 cursor-pointer ma-2" size="40" @click="toggle">
                      <ChecksIcon color="white" v-if="isSelected" />
                    </v-avatar>
                    <span>{{ theme.name }}</span>
                  </v-item>
                </v-item-group>
    
  </v-list>
</template>
