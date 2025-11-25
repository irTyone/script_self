# coding=gbk
import os
import pandas as pd
import shutil
import argparse
from openpyxl import Workbook
from openpyxl.drawing.image import Image
from PIL import Image as PILImage
from openpyxl import load_workbook
import re
import itertools
import time
root_fig_path=r'i:\新建文件夹\fake_positive'
root_path=r'i:\新建文件夹'
root_csv_path=r'i:\新建文件夹\csv'
allowed_extensions=(".png",".jpg",".jpeg",".bmp")
colunm_need=["文件名","output","new_output"]

def ger_parse():
     parse=argparse.ArgumentParser(description="按条件筛选excel数据")
     parse.add_argument("--input",required=True,help="输入存放excel表的目录地址")
     parse.add_argument("--root_path",default="i:\新建文件夹",help="设置一个根目录，路径相关参数就可传入相对路径")
     parse.add_argument("--output",required=True,help="设置新表保存目录地址")
     parse.add_argument("--condition",default="&",help="筛选条件")
     parse.add_argument("--threshold",default=0.7,help="阈值",type=float)
     parse.add_argument("--image_path",default=None,help="图片地址")
     return parse.parse_args()
           

def only_save_fig():
    dirs=os.listdir(root_fig_path)
    new_path=os.path.join(root_path,"only_figs")
    try:
        os.makedirs(new_path,exist_ok=True)
    except Exception as e:
            print(e)
            return None
    for dir in dirs:
        count=0
        dir_name=os.path.join(root_fig_path,dir)
        files=os.listdir(dir_name)
        filter_files=[file for file in files if file.lower().endswith(allowed_extensions) ]
        for i,filter_file in enumerate(filter_files):
            try:
                 new_dir=os.path.join(new_path,dir)
                 os.makedirs(new_dir,exist_ok=True)
            except Exception as e:
                 print(e)
                 return None
            count=i
         
            old_path=os.path.join(os.path.join(root_fig_path,dir),filter_file)
            print(f"{dir}:第{i}个文件:{old_path}")
            filter_file_path=os.path.join(new_dir,filter_file)
            shutil.copy(old_path,filter_file_path)
    print(f"处理完毕：{count}")

def csv_2_xlsx():
     new_csv_path=os.path.join(root_path,"xlsx_files")
     os.makedirs(new_csv_path,exist_ok=True)

     for csvs in os.listdir(root_csv_path):
          csv_path=os.path.join(root_csv_path,csvs)
          df=pd.read_csv(csv_path)
          csv_name=os.path.splitext(csvs)[0]
          df.to_excel(f"{new_csv_path}\{csv_name}.xlsx",index=False)
          print(f"成功：{csv_path}->{new_csv_path}\{csv_name}.xlsx")          
     return




def select_rows_bythreshold(threshold,xlsx_path,output_path,condition,root_path_d=None):
     if root_path_d:
        os.makedirs(os.path.join(root_path,output_path),exist_ok=True)
        input_path=os.path.join(root_path_d,xlsx_path)
        for file in os.listdir(input_path):
            print(f"{file}数据筛选中")
            xlsx_name=os.path.splitext(file)[0]
            df=pd.read_excel(os.path.join(input_path,file))
            condition_write(threshold,condition,output_path,df,xlsx_name)
     else: 
         os.makedirs(output_path,exist_ok=True)
         for file in os.listdir(xlsx_path):
            print(f"{file}数据筛选中")
            xlsx_name=os.path.splitext(file)[0]
            df=pd.read_excel(os.path.join(xlsx_path,file))
            condition_write(threshold,condition,output_path,df,xlsx_name)


            

          
          
def  condition_write(threshold,condition,output_path,df,xlsx_name):
     if condition =="&":
            df_filter=df[(df["output"].astype(float)>threshold)&(df["new_output"].astype(float)>threshold)]
            save_dir=os.path.join(root_path,output_path)
            df_filter=df_filter[colunm_need]
            df_filter.to_excel(os.path.join(save_dir,f"{xlsx_name}.xlsx"))
     elif condition =="|":
            df_filter=df[(df["output"].astype(float)>threshold)|df["new_output"].astype(float)>threshold]
            save_dir=os.path.join(root_path,output_path)
            df_filter=df_filter[colunm_need]
            df_filter.to_excel(os.path.join(save_dir,f"{xlsx_name}.xlsx"))
     elif condition=="org":
            df_filter=df[(df["output"]>threshold)]
            save_dir=os.path.join(root_path,output_path)
            df_filter=df_filter[colunm_need]
            df_filter.to_excel(os.path.join(save_dir,f"{xlsx_name}.xlsx"))
     elif condition =="new":
            df_filter=df[df["new_output"].astype(float)>threshold]
            save_dir=os.path.join(root_path,output_path)
            df_filter=df_filter[colunm_need]
            df_filter.to_excel(os.path.join(save_dir,f"{xlsx_name}.xlsx"))



def  copy_selected_imgs(img_path,input,output,root_path_d=None,on_test=False):
     files=os.path.join(root_path_d,input)
     images_dirs=os.path.join(root_path_d,img_path)
     image_dir=None
     save_dir=os.path.join(root_path_d,output)
     imgs=os.listdir(images_dirs)
     if root_path_d:
          for i,file in enumerate(os.listdir(files)):
               wb=load_workbook(os.path.join(files,file))
               ws=wb.active
               print(f"已经打开{i}个文件{os.path.join(files,file)}")
               n=0
               while(n<len(imgs)):
                    file_name=os.path.splitext(file)[0]
                    # print(file_name)
                    numbers=re.findall(r'\d+$',file_name)
                    print(f"{imgs[n]}第{n}个")
                    if numbers[0]==imgs[n]:
          
                         img_dir_name=imgs[n]
                         image_dir=os.path.join(images_dirs,img_dir_name)
                         print(image_dir)
                         break
                    n=n+1
               count=0
               if image_dir:
                    print(f"图片目录存在{image_dir}")
                    image_dir_name=os.path.basename(image_dir)
                    data_dir=os.path.join(save_dir,f"{image_dir_name}_{time.time()}")
                    # print(data_dir)
                    os.makedirs(data_dir,exist_ok=True)
                    
                   
                    for cell in ws["B"]:
                         # print(cell.value)
                         for img in os.listdir(image_dir):
                              
                              if not on_test:
                                   if cell.value==img:
                                        
                                        shutil.copy(os.path.join(image_dir,cell.value),os.path.join(data_dir,img))
                                        print(f"图片{img}已经转入->{os.path.join(data_dir,img)}")
                              else:
                                   if cell.value!=img and  cell.value!="文件名" :
                                        shutil.copy(os.path.join(image_dir,cell.value),os.path.join(data_dir,img))
                                        print(f"图片{img}已经转入->{os.path.join(data_dir,img)}")
               else:
                    print("未找到对应图片目录")
                    
               wb.close()                   
               image_dir=None
                                   
                                   

                                   
                              
                        
def select_by_colums(col_names:list,csv_path:str,threshold:float,image_dir:str,new_image_dir:str,is_all:bool=False,is_fake:bool=True):
     db=pd.read_csv()
     conut=0
     if is_fake:
          db_filter=db[db[col_names[1]]<threshold]
     else:
         db_filter=db[db[col_names[1]]>threshold]
     for  i,img  in enumerate(os.listdir(image_dir),1):
          if img in db_filter[col_names[0]]:
               shutil.copy(os.path.join(image_dir,img),os.path.join(new_image_dir,img))
               print(f"{img}已经转存入{os.path.join(new_image_dir,img)}")
               count=i
     print(f"共有{count}张图片转移成功，转移率：{count/len(os.listdir(image_dir))}")
     
          


def load_img(img):
     fig=PILImage.open(img.path)
     Size=[]
     width,height=fig.size
     Size[0]=width/7
     Size[1]=height/1.33
     return fig, Size

     
     
     




def main():
    # only_save_fig()
    #  csv_2_xlsx()
    args=ger_parse()
    
    copy_selected_imgs(
         img_path=args.image_path,
         output=args.output,
         input=args.input,
         root_path_d=args.root_path,
         on_test=True
         )
    





if __name__ == "__main__":
   select_by_colums(
     col_names=[],
     csv_path="",
     threshold=0.7,
     image_dir="",
     new_image_dir=""
   )