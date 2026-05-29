<script setup>
import { ref, onMounted, computed, watch } from 'vue';
import axios from '@/utils/axios';
import { useI18n } from 'vue-i18n';
import { useDisplay } from 'vuetify';

const { t } = useI18n();
const { smAndDown, mobile } = useDisplay();

const drawerOpen = ref(false);
const showDrawerToggle = computed(() => smAndDown.value);

watch(mobile, (val) => {
  if (!val) drawerOpen.value = false;
});

const tree = ref([]);
const files = ref([]);
const currentPath = ref('');
const selectedDir = ref('images');
const loading = ref(false);
const error = ref('');
const snackbar = ref(false);
const snackbarText = ref('');
const previewDialog = ref(false);
const previewContent = ref('');
const previewTitle = ref('');
const previewIsImage = ref(false);
const previewUrl = ref('');
const newFolderDialog = ref(false);
const newFolderName = ref('');
const deleteDialog = ref(false);
const deleteTarget = ref(null);
const deleteTargetName = ref('');
const uploadDragover = ref(false);
const editDialog = ref(false);
const editFilePath = ref('');
const editFileName = ref('');
const editContent = ref('');
const editSaving = ref(false);
const renameDialog = ref(false);
const renameTarget = ref(null);
const renameNewName = ref('');

const breadcrumbs = computed(() => {
  if (!currentPath.value) return [];
  const parts = currentPath.value.split('/').filter(Boolean);
  const crumbs = [];
  let acc = '';
  for (const part of parts) {
    acc = acc ? `${acc}/${part}` : part;
    crumbs.push({ name: part, path: acc });
  }
  return crumbs;
});

const loadTree = async () => {
  try {
    const res = await axios.get('/admin/files/tree');
    tree.value = res?.data?.data || [];
  } catch (e) {
    console.error('Failed to load tree', e);
  }
};

const loadFiles = async () => {
  loading.value = true;
  error.value = '';
  try {
    const params = currentPath.value ? { path: currentPath.value } : {};
    const res = await axios.get('/admin/files', { params });
    const data = res?.data?.data || res?.data;
    files.value = data?.files || data || [];
  } catch (err) {
    error.value = err?.response?.data?.message || err?.message || t('Load Failed');
  } finally {
    loading.value = false;
  }
};

const navigateTo = (path) => {
  currentPath.value = path;
  selectedDir.value = path;
  loadFiles();
};

const selectTreeItem = (item) => {
  navigateTo(item.path);
};

const copyUrl = (url) => {
  navigator.clipboard.writeText(url).then(() => {
    snackbarText.value = t('URL copied: ') + url;
    snackbar.value = true;
  }).catch(() => {
    snackbarText.value = url;
    snackbar.value = true;
  });
};

const handleUpload = async (event) => {
  const files = event.target.files || event.dataTransfer?.files;
  if (!files?.length) return;
  uploadDragover.value = false;
  loading.value = true;
  try {
    const formData = new FormData();
    formData.append('path', currentPath.value);
    for (let i = 0; i < files.length; i++) {
      formData.append('files', files[i]);
    }
    await axios.post('/admin/files', formData, {
      headers: { 'Content-Type': 'multipart/form-data' }
    });
    snackbarText.value = t('Upload Success');
    snackbar.value = true;
    await loadFiles();
    await loadTree();
  } catch (err) {
    snackbarText.value = err?.response?.data?.message || err?.message || t('Upload Failed');
    snackbar.value = true;
  } finally {
    loading.value = false;
    event.target.value = '';
  }
};

const onDragOver = (event) => {
  event.preventDefault();
  uploadDragover.value = true;
};
const onDragLeave = () => {
  uploadDragover.value = false;
};
const onDrop = (event) => {
  event.preventDefault();
  handleUpload(event);
};

const createFolder = async () => {
  const name = newFolderName.value.trim();
  if (!name) return;
  try {
    await axios.post('/admin/files', {
      action: 'mkdir',
      path: currentPath.value,
      name
    });
    newFolderDialog.value = false;
    newFolderName.value = '';
    snackbarText.value = t('Folder Created');
    snackbar.value = true;
    await loadFiles();
    await loadTree();
  } catch (err) {
    snackbarText.value = err?.response?.data?.message || err?.message || t('Create Failed');
    snackbar.value = true;
  }
};

const confirmDelete = (item) => {
  deleteTarget.value = item;
  deleteTargetName.value = item.name;
  deleteDialog.value = true;
};

const doDelete = async () => {
  if (!deleteTarget.value) return;
  try {
    await axios.delete('/admin/files', { params: { path: deleteTarget.value.path } });
    deleteDialog.value = false;
    deleteTarget.value = null;
    snackbarText.value = t('Delete Success');
    snackbar.value = true;
    await loadFiles();
    await loadTree();
  } catch (err) {
    deleteDialog.value = false;
    snackbarText.value = err?.response?.data?.message || err?.message || t('Delete Failed');
    snackbar.value = true;
  }
};

const previewFile = async (item) => {
  if (isImage(item.ext)) {
    previewIsImage.value = true;
    previewUrl.value = item.url;
    previewTitle.value = item.name;
    previewContent.value = '';
  } else if (['.md', '.txt', '.json', '.csv'].includes(item.ext)) {
    try {
      const res = await axios.get('/admin/files/preview', { params: { path: item.path } });
      previewContent.value = res?.data?.data?.content || '';
      previewIsImage.value = false;
      previewUrl.value = '';
      previewTitle.value = item.name;
    } catch {
      snackbarText.value = t('Preview not available');
      snackbar.value = true;
      return;
    }
  } else {
    snackbarText.value = t('Preview not supported for this file type');
    snackbar.value = true;
    return;
  }
  previewDialog.value = true;
};

const isEditable = (ext) => {
  return ['.md', '.txt', '.json', '.csv', '.yaml', '.yml'].includes(ext);
};

const editFile = async (item) => {
  try {
    const res = await axios.get('/admin/files/preview', { params: { path: item.path } });
    editFilePath.value = item.path;
    editFileName.value = item.name;
    editContent.value = res?.data?.data?.content || '';
    editDialog.value = true;
  } catch {
    snackbarText.value = t('Failed to load file content');
    snackbar.value = true;
  }
};

const startRename = (item) => {
  renameTarget.value = item;
  renameNewName.value = item.name;
  renameDialog.value = true;
};

const doRename = async () => {
  const newName = renameNewName.value.trim();
  if (!newName || !renameTarget.value || newName === renameTarget.value.name) {
    renameDialog.value = false;
    return;
  }
  try {
    const res = await axios.put('/admin/files/rename', {
      path: renameTarget.value.path,
      newName
    });
    renameDialog.value = false;
    snackbarText.value = t('Rename Success');
    snackbar.value = true;
    await loadFiles();
    await loadTree();
  } catch (err) {
    snackbarText.value = err?.response?.data?.message || err?.message || t('Rename Failed');
    snackbar.value = true;
  }
};

const saveFile = async () => {
  editSaving.value = true;
  try {
    await axios.put('/admin/files/save', {
      path: editFilePath.value,
      content: editContent.value
    });
    editDialog.value = false;
    snackbarText.value = t('File saved successfully');
    snackbar.value = true;
  } catch (err) {
    snackbarText.value = err?.response?.data?.message || err?.message || t('Save failed');
    snackbar.value = true;
  } finally {
    editSaving.value = false;
  }
};

const formatSize = (bytes) => {
  if (!bytes) return '-';
  if (bytes < 1024) return bytes + ' B';
  if (bytes < 1024 * 1024) return (bytes / 1024).toFixed(1) + ' KB';
  return (bytes / (1024 * 1024)).toFixed(1) + ' MB';
};

const isImage = (ext) => {
  return ['.jpg', '.jpeg', '.png', '.gif', '.webp', '.svg', '.bmp'].includes(ext);
};

const fileIcon = (item) => {
  if (item.isDir) return 'mdi-folder';
  if (isImage(item.ext)) return 'mdi-file-image';
  const map = {
    '.md': 'mdi-language-markdown',
    '.pdf': 'mdi-file-pdf-box',
    '.zip': 'mdi-folder-zip',
    '.json': 'mdi-code-json',
    '.txt': 'mdi-file-document',
    '.csv': 'mdi-file-delimited',
    '.py': 'mdi-language-python',
    '.js': 'mdi-nodejs',
    '.html': 'mdi-language-html5',
    '.css': 'mdi-language-css3',
    '.geojson': 'mdi-map',
    '.kml': 'mdi-map-marker',
    '.shp': 'mdi-vector-polygon'
  };
  return map[item.ext] || 'mdi-file';
};

const dirLabels = {
  'images': 'Images',
  'markdown': 'Markdown',
  'avatars': 'Avatars',
  'geodata': 'Geodata',
  'order_results': 'Order Results'
};

onMounted(async () => {
  await loadTree();
  navigateTo('images');
});
</script>

<template>
  <v-card variant="outlined">
    <div class="d-flex file-manager-container">
      <!-- Left sidebar: directory tree (desktop: inline, mobile: overlay drawer) -->
      <v-navigation-drawer
        v-if="!showDrawerToggle"
        permanent
        location="left"
        width="220"
        class="border-e"
      >
        <div class="tree-nav">
          <v-list density="compact" nav class="py-0">
            <v-list-item
              v-for="dir in tree"
              :key="dir.path"
              :active="selectedDir === dir.path"
              :title="t(dirLabels[dir.name] || dir.name)"
              :prepend-icon="'mdi-folder'"
              @click="selectTreeItem(dir)"
              color="primary"
            >
              <template #append>
                <v-chip size="x-small" variant="flat" color="medium-emphasis" class="bg-grey-lighten-3">{{ dir.count }}</v-chip>
              </template>
            </v-list-item>
          </v-list>
        </div>
      </v-navigation-drawer>

      <v-navigation-drawer
        v-else
        v-model="drawerOpen"
        temporary
        location="left"
        width="220"
      >
        <div class="tree-nav">
          <v-list density="compact" nav class="py-0">
            <v-list-item
              v-for="dir in tree"
              :key="dir.path"
              :active="selectedDir === dir.path"
              :title="t(dirLabels[dir.name] || dir.name)"
              :prepend-icon="'mdi-folder'"
              @click="selectTreeItem(dir); drawerOpen = false"
              color="primary"
            >
              <template #append>
                <v-chip size="x-small" variant="flat" color="medium-emphasis" class="bg-grey-lighten-3">{{ dir.count }}</v-chip>
              </template>
            </v-list-item>
          </v-list>
        </div>
      </v-navigation-drawer>

      <!-- Right content area -->
      <div
        class="flex-grow-1 d-flex flex-column content-area"
        @dragover="onDragOver"
        @dragleave="onDragLeave"
        @drop="onDrop"
        :class="{ 'bg-primary-lighten-5': uploadDragover }"
      >
        <!-- Toolbar -->
        <div class="file-toolbar">
          <div class="file-toolbar-left">
            <v-btn
              v-if="showDrawerToggle"
              icon="mdi-menu"
              variant="text"
              size="small"
              @click="drawerOpen = !drawerOpen"
              class="mr-1"
            />
            <v-breadcrumbs density="compact" class="px-0 breadcrumbs-custom">
              <v-breadcrumbs-item
                v-for="(crumb, i) in breadcrumbs"
                :key="i"
                :disabled="i === breadcrumbs.length - 1"
                @click="navigateTo(crumb.path)"
                style="cursor: pointer"
              >
                {{ t(dirLabels[crumb.name] || crumb.name) }}
              </v-breadcrumbs-item>
            </v-breadcrumbs>
          </div>
          <div class="file-toolbar-actions">
            <v-btn variant="outlined" size="small" :prepend-icon="smAndDown ? undefined : 'mdi-folder-plus'" :icon="smAndDown ? 'mdi-folder-plus' : undefined" @click="newFolderDialog = true">
              <span v-if="!smAndDown">{{ $t('New Folder') }}</span>
            </v-btn>
            <v-btn color="primary" size="small" :prepend-icon="smAndDown ? undefined : 'mdi-upload'" :icon="smAndDown ? 'mdi-upload' : undefined" @click="$refs.fileInput.click()" :loading="loading">
              <span v-if="!smAndDown">{{ $t('Upload') }}</span>
            </v-btn>
          </div>
          <input ref="fileInput" type="file" multiple style="display:none" @change="handleUpload" />
        </div>

        <!-- Upload overlay -->
        <div
          v-if="uploadDragover"
          class="d-flex align-center justify-center"
          style="position: absolute; inset: 0; background: rgba(var(--v-theme-primary), 0.08); z-index: 10; pointer-events: none"
        >
          <div class="text-center">
            <v-icon size="48" color="primary">mdi-cloud-upload</v-icon>
            <p class="text-h6 text-primary mt-2">{{ $t('Drop files here') }}</p>
          </div>
        </div>

        <!-- Error -->
        <v-alert v-if="error" type="error" variant="tonal" class="ma-3" closable @click:close="error = ''">{{ error }}</v-alert>

        <!-- Loading -->
        <v-progress-linear v-if="loading" indeterminate color="primary" />

        <!-- File list -->
        <div class="pa-3 flex-grow-1" style="overflow-y: auto">
          <div v-if="!loading && files.length === 0" class="text-center py-12">
            <v-icon size="64" color="medium-emphasis">mdi-folder-open-outline</v-icon>
            <p class="text-medium-emphasis mt-2">{{ $t('Empty Directory') }}</p>
            <p class="text-caption text-medium-emphasis">{{ $t('Click Upload File button or drag files here') }}</p>
          </div>

          <v-row v-if="!loading && files.length > 0">
            <v-col
              v-for="item in files"
              :key="item.path"
              cols="6" sm="4" md="3" lg="2" xl="2"
            >
              <v-card
                variant="outlined"
                class="file-card"
                :class="{ 'file-card--dir': item.isDir }"
                @click="item.isDir ? navigateTo(item.path) : previewFile(item)"
              >
                <div v-if="isImage(item.ext)" class="file-thumbnail d-flex align-center justify-center">
                  <img :src="item.url" class="file-thumb-img" loading="lazy" />
                </div>
                <div v-else class="file-thumbnail d-flex align-center justify-center">
                  <v-icon :color="item.isDir ? 'warning' : 'medium-emphasis'" size="48">
                    {{ fileIcon(item) }}
                  </v-icon>
                </div>
                <v-card-text class="pa-2">
                  <p class="text-body-2 text-truncate mb-1" style="max-width: 100%">{{ item.name }}</p>
                  <p class="text-caption text-medium-emphasis" v-if="!item.isDir">{{ formatSize(item.size) }}</p>
                </v-card-text>
                <v-card-actions class="pa-1 justify-end file-actions">
                  <v-btn
                    v-if="isEditable(item.ext)"
                    density="compact"
                    icon="mdi-pencil"
                    variant="text"
                    size="x-small"
                    color="info"
                    @click.stop="editFile(item)"
                    :title="$t('Edit')"
                  />
                  <v-btn
                    density="compact"
                    icon="mdi-rename-box"
                    variant="text"
                    size="x-small"
                    color="warning"
                    :disabled="item.inUse"
                    @click.stop="startRename(item)"
                    :title="item.inUse ? $t('This file is in use and cannot be renamed') : $t('Rename')"
                  />
                  <v-btn
                    density="compact"
                    icon="mdi-content-copy"
                    variant="text"
                    size="x-small"
                    color="success"
                    @click.stop="copyUrl(item.url)"
                    :title="$t('Copy URL')"
                  />
                  <v-btn
                    density="compact"
                    icon="mdi-delete"
                    variant="text"
                    size="x-small"
                    color="error"
                    @click.stop="confirmDelete(item)"
                    :title="$t('Delete')"
                  />
                </v-card-actions>
              </v-card>
            </v-col>
          </v-row>
        </div>
      </div>
    </div>
  </v-card>

  <!-- Preview dialog -->
  <v-dialog v-model="previewDialog" :fullscreen="mobile" max-width="720">
    <v-card>
      <v-card-title class="d-flex align-center">
        <span class="text-truncate">{{ previewTitle }}</span>
        <v-spacer />
        <v-btn icon variant="text" density="compact" @click="previewDialog = false">
          <v-icon>mdi-close</v-icon>
        </v-btn>
      </v-card-title>
      <v-card-text>
        <div v-if="previewIsImage" class="d-flex justify-center">
          <img :src="previewUrl" style="max-width: 100%; max-height: 60vh" />
        </div>
        <div v-else class="preview-content pa-3" style="max-height: 60vh; overflow-y: auto; background: #f5f5f5; border-radius: 8px; font-family: monospace; white-space: pre-wrap; font-size: 13px">
          {{ previewContent }}
        </div>
      </v-card-text>
      <v-card-actions class="justify-end" v-if="previewUrl">
        <v-btn variant="text" color="primary" @click="copyUrl(previewUrl)">{{ $t('Copy URL') }}</v-btn>
      </v-card-actions>
    </v-card>
  </v-dialog>

  <!-- Edit dialog -->
  <v-dialog v-model="editDialog" :fullscreen="mobile" max-width="900">
    <v-card>
      <v-card-title class="d-flex align-center">
        <v-icon class="mr-2">mdi-pencil</v-icon>
        <span class="text-truncate">{{ editFileName }}</span>
        <v-spacer />
        <v-btn icon variant="text" density="compact" @click="editDialog = false">
          <v-icon>mdi-close</v-icon>
        </v-btn>
      </v-card-title>
      <v-card-text>
        <v-textarea
          v-model="editContent"
          variant="outlined"
          hide-details
          rows="20"
          style="font-family: 'Consolas', 'Courier New', monospace; font-size: 14px; line-height: 1.6"
          auto-grow
        />
      </v-card-text>
      <v-card-actions class="justify-end pa-4">
        <v-btn variant="text" @click="editDialog = false">{{ $t('Cancel') }}</v-btn>
        <v-btn color="primary" @click="saveFile" :loading="editSaving">{{ $t('Save') }}</v-btn>
      </v-card-actions>
    </v-card>
  </v-dialog>

  <!-- Rename dialog -->
  <v-dialog v-model="renameDialog" max-width="400">
    <v-card>
      <v-card-title>{{ $t('Rename') }}</v-card-title>
      <v-card-text>
        <v-text-field v-model="renameNewName" :label="$t('New Name')" variant="outlined" autofocus @keyup.enter="doRename" />
      </v-card-text>
      <v-card-actions class="justify-end">
        <v-btn variant="text" @click="renameDialog = false">{{ $t('Cancel') }}</v-btn>
        <v-btn color="primary" @click="doRename">{{ $t('Confirm') }}</v-btn>
      </v-card-actions>
    </v-card>
  </v-dialog>

  <!-- New folder dialog -->
  <v-dialog v-model="newFolderDialog" max-width="400">
    <v-card>
      <v-card-title>{{ $t('New Folder') }}</v-card-title>
      <v-card-text>
        <v-text-field v-model="newFolderName" :label="$t('Folder Name')" variant="outlined" autofocus @keyup.enter="createFolder" />
      </v-card-text>
      <v-card-actions class="justify-end">
        <v-btn variant="text" @click="newFolderDialog = false">{{ $t('Cancel') }}</v-btn>
        <v-btn color="primary" @click="createFolder">{{ $t('Create') }}</v-btn>
      </v-card-actions>
    </v-card>
  </v-dialog>

  <!-- Delete confirm -->
  <v-dialog v-model="deleteDialog" max-width="400">
    <v-card>
      <v-card-title>{{ $t('Confirm Delete') }}</v-card-title>
      <v-card-text>
        {{ $t('Are you sure to delete') }} "{{ deleteTargetName }}"?
      </v-card-text>
      <v-card-actions class="justify-end">
        <v-btn variant="text" @click="deleteDialog = false">{{ $t('Cancel') }}</v-btn>
        <v-btn color="error" @click="doDelete">{{ $t('Delete') }}</v-btn>
      </v-card-actions>
    </v-card>
  </v-dialog>

  <!-- Snackbar -->
  <v-snackbar v-model="snackbar" variant="flat" location="top center" timeout="2000" color="primary" rounded="md">
    {{ snackbarText }}
  </v-snackbar>
</template>

<style scoped>
.file-manager-container {
  min-height: 70vh;
  position: relative;
}
.tree-nav {
  height: 100%;
  overflow-y: auto;
}
.content-area {
  position: relative;
  min-width: 0;
}
.file-toolbar {
  display: flex;
  align-items: center;
  gap: 4px;
  padding: 8px 12px;
  border-bottom: 1px solid rgba(var(--v-border-color), var(--v-border-opacity));
  flex-shrink: 0;
  flex-wrap: wrap;
}
.file-toolbar-left {
  display: flex;
  align-items: center;
  flex: 1 1 auto;
  min-width: 0;
}
.file-toolbar-actions {
  display: flex;
  align-items: center;
  gap: 4px;
  flex-shrink: 0;
}
.breadcrumbs-custom {
  flex: 1 1 auto;
  min-width: 0;
  overflow: hidden;
}
.breadcrumbs-custom :deep(.v-breadcrumbs) {
  flex-wrap: nowrap;
}
@media (max-width: 600px) {
  .file-toolbar {
    padding: 6px 8px;
    gap: 2px;
  }
  .file-toolbar-actions {
    gap: 2px;
  }
}
.file-card {
  cursor: pointer;
  transition: box-shadow 0.2s;
}
.file-card:hover {
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.12);
}
.file-card--dir:hover {
  border-color: rgb(var(--v-theme-warning));
}
.file-thumbnail {
  height: 120px;
  overflow: hidden;
  background: #fafafa;
}
.file-thumb-img {
  max-width: 100%;
  max-height: 120px;
  object-fit: contain;
}
.file-actions {
  transition: opacity 0.15s;
}
.preview-content {
  line-height: 1.6;
}
</style>
