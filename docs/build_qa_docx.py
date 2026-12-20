# -*- coding: utf-8 -*-
"""生成《202405100113-邬逸帆-代码问答卷》DOCX（统一三问版）。"""
import os

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.shared import Pt, RGBColor

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "..", "202405100113-邬逸帆-代码问答卷.docx")


def cn(doc):
    st = doc.styles["Normal"]
    st.font.name = "微软雅黑"
    st.font.size = Pt(10.5)
    st.element.rPr.rFonts.set(qn("w:eastAsia"), "微软雅黑")


def para(doc, text, size=10.5, bold=False, color=None, space_after=4):
    p = doc.add_paragraph()
    r = p.add_run(text)
    r.font.size = Pt(size)
    r.bold = bold
    if color:
        r.font.color.rgb = RGBColor(*color)
    p.paragraph_format.space_after = Pt(space_after)
    return p


def bullet(doc, text):
    p = doc.add_paragraph(style="List Bullet")
    r = p.add_run(text)
    r.font.size = Pt(10.5)
    p.paragraph_format.space_after = Pt(2)


def heading(doc, text, size=14):
    p = doc.add_paragraph()
    r = p.add_run(text)
    r.bold = True
    r.font.size = Pt(size)
    r.font.color.rgb = RGBColor(0x3C, 0x6E, 0x9F)
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(4)


def build():
    doc = Document()
    cn(doc)
    title = doc.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = title.add_run("代码问答卷")
    r.bold = True
    r.font.size = Pt(22)

    meta = doc.add_paragraph()
    meta.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = meta.add_run("邬逸帆　202405100113　物联网 241　指导教师：邱景")
    r.font.size = Pt(10.5)
    r.font.color.rgb = RGBColor(0x55, 0x55, 0x55)

    para(doc, "题目：RSS 阅读器（基础版：B3 RSS 阅读器；增强版：基础版 + P6 备份与恢复）",
         size=10.5, color=(0x33, 0x33, 0x33), space_after=10)

    heading(doc, "1. 数据是如何存储的？")
    para(doc, "全部保存在手机本地，不依赖云端服务器。")
    bullet(doc, "业务数据用 Room（SQLite）数据库 yueliu.db，共两张表：")
    bullet(doc, "　feeds：订阅源，url 唯一索引防止重复订阅；")
    bullet(doc, "　articles：文章，link 唯一索引去重、feedId 外键级联删除、publishedAt 索引排序，"
                "保存标题、正文 HTML、摘要、已读/收藏状态。")
    bullet(doc, "数据访问用 DAO（FeedDao、ArticleDao），查询返回 LiveData，数据变化后界面自动刷新；"
                "写入用事务保证一致（如添加订阅时同时插入订阅源与文章）。")
    bullet(doc, "应用偏好（自动刷新、通知、水印开关等）用 SharedPreferences 保存。")
    bullet(doc, "（增强版）备份与恢复：把订阅源、文章和阅读状态序列化为带 schemaVersion 的 JSON 文件，"
                "存到应用私有目录或通过系统文件选择器（SAF）导出；恢复时按 url / link 去重合并，"
                "整个过程在一个事务里完成。")

    heading(doc, "2. UI 是如何设计的？")
    para(doc, "原生 Android（Java 17）+ XML 布局 + ViewBinding，Material 3 主题（支持深色模式）。")
    bullet(doc, "结构：单 Activity + 底部导航 3 个 Tab（订阅 / 文章 / 设置）；"
                "另有添加订阅、文章详情（增强版还有备份与恢复）等独立页面。")
    bullet(doc, "列表：RecyclerView + ListAdapter/DiffUtil 局部刷新；文章页用 TabLayout 分"
                "「推荐 / 未读 / 收藏」三档，SwipeRefreshLayout 下拉刷新。")
    bullet(doc, "详情：用 WebView 渲染 RSS 原文 HTML，并注入自适应 CSS（图片不超屏宽、"
                "代码块横向滚动、prefers-color-scheme 深色适配）。")
    bullet(doc, "状态：统一封装 StateView 组件提供 加载 / 空 / 错误 三态，错误态带「重试」按钮；"
                "列表已有内容时用 Snackbar + 重试，不遮挡内容。")
    bullet(doc, "适配：按 WindowInsets 处理 Android 15 强制边到边；界面左下角常驻"
                "「学号 + 姓名」水印（可在设置页关闭）。")
    bullet(doc, "交互：进入详情即标记已读、星标收藏、分享、用浏览器打开原文。")

    heading(doc, "3. 本 APP 哪部分功能需要联网？")
    para(doc, "只有「获取新内容」需要联网：")
    bullet(doc, "添加订阅时抓取并解析 RSS / Atom 源（OkHttp）；")
    bullet(doc, "下拉刷新订阅源；")
    bullet(doc, "WorkManager 后台自动刷新（每 6 小时、仅联网时执行）。")
    para(doc, "其余功能全部可离线使用：阅读已缓存的文章正文（正文里的图片仍需联网加载）、"
              "推荐/未读/收藏三档筛选、收藏与已读状态、设置、本地通知，以及（增强版）"
              "备份与恢复（纯本地文件）。应用没有自建服务器，也不会上传用户数据。")

    doc.save(OUT)
    print("saved:", os.path.abspath(OUT))


if __name__ == "__main__":
    build()
