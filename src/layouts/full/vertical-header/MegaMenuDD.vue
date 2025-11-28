<script setup lang="ts">
import { ref } from 'vue';
const dropdownMenu = ref([
  { header: 'Quick User' },
  { header: 'Application' },
  { header: 'Basic Feature' },
  {
    link: 'Social Profile',
    href: 'https://itopmap.com/user/social-profile/posts'
  },
  {
    link: 'Chat',
    href: 'https://itopmap.com/app/chat'
  },
  {
    link: 'Color',
    href: 'https://itopmap.com/utils/util-color'
  },
  {
    link: 'Account Profile',
    href: 'https://itopmap.com/user/account-profile/profile1'
  },
  {
    link: 'Dashboard',
    href: 'https://itopmap.com/app/kanban/board'
  },
  {
    link: 'Typography',
    href: 'https://itopmap.com/utils/util-typography'
  },
  {
    link: 'User Card',
    href: 'https://itopmap.com/user/card/card1'
  },
  {
    link: 'Email',
    href: 'https://itopmap.com/app/mail'
  },
  {
    link: 'Shadow',
    href: 'https://itopmap.com/utils/util-shadow'
  },
  {
    link: 'User List',
    href: 'https://itopmap.com/user/list/list2'
  },
  {
    link: 'Calendar',
    href: 'https://itopmap.com/app/calendar'
  },
  {
    link: 'Icon',
    href: 'https://itopmap.com/icons/tabler-icons'
  },
  {
    link: 'Contact Information',
    href: 'https://itopmap.com/app/contact/c-card'
  },
  {
    link: 'E-commerce',
    href: 'https://itopmap.com/e-commerce/products'
  },
  {
    link: 'Element',
    href: 'https://itopmap.com/basic/accordion'
  }
]);
</script>

<template>
  <!-- ---------------------------------------------- -->
  <!-- mega menu DD -->
  <!-- ---------------------------------------------- -->
  <div>
    <v-row>
      <v-col cols="12" lg="4">
        <img src="@/assets/images/background/mega-bg.svg" />
      </v-col>
      <v-col cols="12" lg="8">
        <v-list density="compact" class="overflow-hidden pt-6">
          <v-row no-gutters>
            <template v-for="(item, i) in dropdownMenu" :key="i">
              <v-col cols="6" sm="4">
                <v-list-item v-if="item.header" rounded="md">
                  <!-- @ts-ignore -->
                  <v-list-item-title class="text-subtitle-1">{{ $t(item.header as string)}}</v-list-item-title>
                </v-list-item>
                <v-list-item v-if="item.link" :href="item.href" rounded="md" active-color="secondary" target="_blank">
                  <template v-slot:prepend>
                    <v-icon class="text-8 mr-2">mdi-circle</v-icon>
                  </template>
                  <!-- @ts-ignore -->
                  <v-list-item-title class="text-subtitle-1 font-weight-regular">{{ $t(item.link as string)}} </v-list-item-title>
                </v-list-item>
              </v-col>
            </template>
          </v-row>
        </v-list>
      </v-col>
    </v-row>
  </div>
</template>
