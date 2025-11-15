<!-- src/components/ServiceTable.vue -->
<template>
  <div>
    <el-card class="box-card">
      <div class="header">
        <h2>PingWatch 服务监控面板</h2>
        <el-button type="primary" @click="dialogVisible = true">+ 添加服务</el-button>
      </div>

      <el-table :data="services" border style="width: 100%">
        <el-table-column prop="name" label="服务名称" width="180" />
        <el-table-column prop="url" label="URL" />
        <el-table-column label="状态" width="100">
          <template #default="scope">
            <el-tag :type="scope.row.last_status === 'UP' ? 'success' : 'danger'">
              {{ scope.row.last_status || 'Unknown' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="last_checked" label="最后检测时间" width="200" />
        <el-table-column label="操作" width="100">
          <template #default="scope">
            <el-button size="small" type="danger" @click="remove(scope.row.id)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>

      <el-empty v-if="services.length === 0" description="暂无服务，请添加" />

      <!-- 添加服务对话框 -->
      <el-dialog v-model="dialogVisible" title="添加服务" width="30%">
        <el-form :model="newService">
          <el-form-item label="服务名称">
            <el-input v-model="newService.name" />
          </el-form-item>
          <el-form-item label="服务URL">
            <el-input v-model="newService.url" />
          </el-form-item>
          <el-form-item label="检测间隔(分钟)">
            <el-input-number v-model="newService.interval" :min="1" />
          </el-form-item>
        </el-form>
        <template #footer>
          <el-button @click="dialogVisible = false">取消</el-button>
          <el-button type="primary" @click="addNewService">确定</el-button>
        </template>
      </el-dialog>
    </el-card>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { getServices, addService, deleteService } from '../api/service.js'
import { ElMessage } from 'element-plus'

const services = ref([])
const dialogVisible = ref(false)
const newService = ref({ name: '', url: '', interval: 5 })

const loadData = async () => {
  const res = await getServices()
  services.value = res.data
}

const addNewService = async () => {
  if (!newService.value.name || !newService.value.url) {
    ElMessage.error('请填写完整信息')
    return
  }
  await addService(newService.value)
  ElMessage.success('服务添加成功')
  dialogVisible.value = false
  newService.value = { name: '', url: '', interval: 5 }
  await loadData()
}

const remove = async (id) => {
  await deleteService(id)
  ElMessage.success('删除成功')
  await loadData()
}

// 自动刷新
onMounted(() => {
  loadData()
  setInterval(loadData, 10000)
})
</script>

<style scoped>
.box-card {
  margin: 40px auto;
  width: 900px;
  padding: 20px;
}
.header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
}
</style>
