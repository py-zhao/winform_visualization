using System;
using System.Collections.Generic;
using System.ComponentModel;
using System.Data;
using System.Diagnostics;
using System.Drawing;
using System.IO;
using System.Linq;
using System.Text;
using System.Threading.Tasks;
using System.Windows.Forms;

namespace sum1._1
{
    public partial class Form1 : Form
    {
        public string str1 = "";

        public Form1()
        {
            InitializeComponent();
        }

        public String lujing;
        string path = "";
        List<string> strListPicture = new List<string>();

        private void button1_Click(object sender, EventArgs e)
        {
            OpenFileDialog ofd = new OpenFileDialog();  //ofd类
            ofd.Title = "获取图片";  //窗口名
            ofd.InitialDirectory = @"C:\"; //打开的路径
            ofd.Multiselect = true;  //是否允许多选
            ofd.Filter = "图片文件|*.jpg|所有文件|*.*"; //支持的文件格式
            ofd.ShowDialog();  //打开选择窗口
            string[] picturePath = ofd.FileNames;  //将选择的图片的路径存储到picturePath
            listBox1.Items.Clear();  //清空窗口
            for (int i = 0; i < picturePath.Length; i++)
            {
                listBox1.Items.Add(Path.GetFileName(picturePath[i]));  //显示图片名
                strListPicture.Add(picturePath[i]);  //储存图片路径
            }
            if (listBox1.Items.Count != 0)
            {
                Bitmap picture = new Bitmap(picturePath[0]);  //显示第一张图片
                pictureBox1.Image = picture;
            }
            // OpenFileDialog file = new OpenFileDialog();
            // file.ShowDialog();
            // string url = file.FileName;
            // lujing = url;
            // if (url != null)
            // {
            //     this.pictureBox1.Image = Image.FromFile(url);
            //}
            // path = System.IO.Path.GetFileName(url);
        }

        private void button2_Click(object sender, EventArgs e)
        {
            string command = $"cd /d d: && python D:\\Sprinkler\\yolov5-master\\detect.py --weights D:\\Sprinkler\\yolov5-master\\runs\\train\\8-300-4100sybest\\weights\\best.pt --conf 0.9 --source {str1}";
            //string command = "ipconfig";//测试
            // 创建Process对象
            Process process = new Process();
            try
            {
                process.StartInfo.FileName = "cmd.exe"; // 指定要执行的程序为cmd.exe          
                process.StartInfo.Arguments = "/c " + command; // 添加参数，/c 表示执行完命令后关闭窗口
                                                               //process.StartInfo.Arguments = command; // 添加参数，/c 表示执行完命令后关闭窗口

                process.StartInfo.UseShellExecute = false; // 不使用系统外壳程序启动进程
                process.StartInfo.RedirectStandardOutput = true; // 重定向标准输出
                process.StartInfo.CreateNoWindow = true; // 不创建新的窗口
                //启动进程
                process.Start();

                // 读取命令执行结果
                string output = process.StandardOutput.ReadToEnd();
                process.WaitForExit(); // 等待进程退出
            }
            finally
            {
                // 结束进程
                if (!process.HasExited)
                {
                    process.Kill();
                }
                process.Dispose();
            }
            //MessageBox.Show(output);
            string fileName = System.IO.Path.GetFileName(str1); //获取文件名
            string output1 = "D:\\Sprinkler\\yolov5-master\\runs\\detect\\" + fileName;
            pictureBox2.Image = Image.FromFile(output1);
        }

        private void listBox1_SelectedIndexChanged(object sender, EventArgs e)
        {
            str1 = strListPicture[listBox1.SelectedIndex].ToString();
            Bitmap picture = new Bitmap(strListPicture[listBox1.SelectedIndex]);
            pictureBox1.Image = picture;
        }

    }
}
