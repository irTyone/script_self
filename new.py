@router.post("/multi_check/")
async def process_file_by_uuid(
    file_uuid: str,
    session: Session = Depends(get_session),
    current_user:str=Depends(get_current_user)
):
    try:
        # 验证并转换 UUID
       
        
        
        # 打印找到的文件信息
        print(f"找到文件记录:")
        print(f"  - 文件名: {file_record.filename}")
        print(f"  - 文件路径: {file_record.file_path}")
        print(f"  - OCR 参数: {file_record.ocr_closed}")
        print(f"  - 上传时间: {file_record.up_time}")
        print(f"  - 过期时间: {file_record.out_datatime}")
        
        # 检查文件是否过期
        file_out_dt = file_record.out_datatime
        if file_out_dt.tzinfo is None:  # 如果是 naive
            file_out_dt = file_out_dt.replace(tzinfo=timezone.utc)
        if file_out_dt < datetime.now(timezone.utc):
            raise HTTPException(status_code=410, detail="文件已过期")
        # 检查文件是否存在
        file_path = Path(file_record.file_path)
        if not file_path.exists():
            raise HTTPException(
                status_code=404, 
                detail=f"文件系统中未找到文件: {file_record.file_path}"
            )
        
        # 读取文件内容
        with open(file_path, 'rb') as f:
            file_content = f.read()
        file_save_path=os.path.join(ABSOLUTE_PATH,file_record.file_path)

        # 准备调用外部 API 的数据
        files = {
            'file': (file_record.filename, file_content, 'application/pdf')
        }
        
        data = {
            'id': str(file_record.id)  # 使用文件的 UUID 作为 id
        }
        
        # 如果有 OCR 参数，添加到 data 中
        if file_record.ocr_closed is not None:
            data['ocr_close'] = file_record.ocr_closed
        
        # 调用外部 API
        async with httpx.AsyncClient(timeout=300.0) as client:
            
            response = await client.post(
                SINGLE_API_URL,
                data=data,
                files=files
            )
            
            # 打印响应
            print(f"\n跨篇  响应:")
            print(f"状态码: {response.status_code}")
            
            # 解析响应内容
            try:
                response_data = response.json()
                print("响应内容 (JSON):")
                print(json.dumps(response_data, indent=2, ensure_ascii=False))
                print(type(response_data))
               
                if (session,response_data,file_id,current_user.username):
                    print("成功入库")
                
            except json.JSONDecodeError:
                response_data = response.text
              
            
            # 更新数据库中的 last_time
            file_record.last_time = datetime.now(timezone.utc)
            
            # 根据响应更新检测状态
            if response.status_code == 200:
                file_record.is_multi = True  # 标记已进行单片检测
                session.add(file_record)
                session.commit()
                print(f"\n数据库已更新，last_time: {file_record.last_time}")
            
            # 返回结果
            return JSONResponse(
                status_code=response.status_code,
                content={
                    "status": "success" if response.status_code == 200 else "error",
                    "file_info": {
                        "uuid": str(file_record.id),
                        "filename": file_record.filename,
                        "ocr_closed": file_record.ocr_closed,
                        "file_path": file_record.file_path
                    },
                    "api_response": response_data
                }
            )
            
    except httpx.TimeoutException:
        error_msg = "请求超时，单片检测响应时间过长"
        print(f"错误: {error_msg}")
        raise HTTPException(status_code=504, detail=error_msg)
    
    except httpx.RequestError as e:
        error_msg = f"请求单片检测任务时发生错误: {str(e)}"
        print(f"错误: {error_msg}")
        raise HTTPException(status_code=503, detail=error_msg)
    
    except HTTPException:
        raise  # 重新抛出 HTTP 异常
    
    except Exception as e:
        error_msg = f"处理请求时发生未知错误: {str(e)}"
        print(f"错误: {error_msg}")
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=error_msg)