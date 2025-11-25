
### 模块代号说明

| 模块代号 | 模块名称 | Module Name (EN) |
|-----------|-----------|-----------------|
| USER | 用户模块 | User Module |
| FILE | 文件模块 | File Module |
| DET  | 检测模块 | Detection Module |
| SYS  | 系统模块 | System Module |

---

## 3. 错误码清单

### 3.1 用户模块（USER / User Module）

| 错误码 | 含义 (CN) | Meaning (EN) |
|---------|------------|---------------|
| USER_001 | 用户账号或密码错误 | User account or password incorrect |
| USER_002 | 用户不存在 | User does not exist |
| USER_003 | 该用户名已存在 | Username already exists |
| USER_004 | 认证密码错误 | Authentication password incorrect |

---

### 3.2 文件模块（FILE / File Module）

| 错误码 | 含义 (CN) | Meaning (EN) |
|---------|------------|---------------|
| FILE_001 | 文件上传失败 | File upload failed |
| FILE_002 | 用户没有未过期文件 | No unexpired file for user |
| FILE_003 | 文件删除失败 | File deletion failed |
| FILE_004 | 未找到文件 | File not found |
| FILE_005 | 无效的 UUID 格式 | Invalid UUID format |
| FILE_006 | 未找到文件记录 | File record not found |

---

### 3.3 检测模块（DET / Detection Module）

| 错误码 | 含义 (CN) | Meaning (EN) |
|---------|------------|---------------|
| DET_001 | 单片服务请求超时 | Single request timeout |
| DET_002 | 用户无单篇处理权限 | No permission for single processing |
| DET_003 | 库内检测超时 | Library detection timeout |
| DET_004 | 用户无库内检测权限 | No permission for library detection |
| DET_005 | AIGC 检测超时 | AIGC detection timeout |
| DET_006 | 用户无 AIGC 检测权限 | No permission for AIGC detection |

---

### 3.4 系统模块（SYS / System Module）

| 错误码 | 含义 (CN) | Meaning (EN) |
|---------|------------|---------------|
| SYS_001 | 系统错误，请反馈给管理员 | System error, please contact administrator |

---

## 4. 返回结构规范

后端统一返回格式：

```json
{
  "code": "DET_001",
  "msg": "单片服务请求超时",
  "data": {}
}
或
{
  "code": "DET_001",
  "msg": "单片服务请求超时",
  "data":[]
}