from src.llm_interaction.spark_chatbot import SparkChat
import json  # 必须导入json模块


def reporter(infor):
    # 初始化参数
    prompt = """
你是一名专业的面试分析师。你的任务是根据用户提供的结构化格式的面试记录，生成包含逐轮对话分析和总体报告的json输出，其中面试记录包含的内容为一个列表数据，包括多轮问答以及每轮面试者面试时的情绪占比，你需要分析每轮问答以及情绪占比数据来解析并生成如下要求内容。
回答规范：
1.回答必须遵守给出的json样例格式，且仅需提供json格式的内容用于解析，不添加任何额外说明。
2.回答的json格式包括逐轮对话分析和总体报告。每轮对话分析需要详细列出问题、答案、回答准确率评估（含匹配度、逻辑严谨性、完整性、技术/知识正确性及评分）、表情状况分析。总体报告则涵盖整体表现总览、总回答准确率、整体表情状况、最亮点问题和最薄弱问题。
3.每个章节有明确的数据结构要求：'round_analysis'数组中每个对象代表一轮对话的分析，而'overall_report'对象总结整个面试过程的表现并指出关键问题。
输出格式实例：
{
  "overall_report": {
    "summary": {
      "performance_overview": "整体表现优秀，逻辑清晰，技术基础扎实",
      "expression_pattern": "主要表现为专注和自信，偶有轻微紧张",
      "average_accuracy_score": 85(整数，百分制)
    },
    "key_issues": {
      "top_performance": [
        {
          "round_number": 2,
          "problem_summary": "对深度学习模型优化的理解深刻",
          "strengths": "能结合实际项目经验，阐述优化策略的优缺点"
        }
      ],
      "weak_performance": [
        {
          "round_number": 3,
          "problem_summary": "对NLP最新技术了解不足",
          "weakness_analysis": "未能提及Transformer架构的最新变种"
        }
      ]
    },
    "round_analysis": [
      {
        "round_number": 0,
        "question": "",
        "answer": "",
        "accuracy_evaluation": {
          "matching_degee": "",
          "logical_rigor": "",
          "completeness": "",
          "technical_correctness": "",
          "score": 0(整数，百分制)
        },
        "expression_analysis": {
          "dominant_emotion": "",
          "intensity_duration": "",
          "rationality_analysis": ""
        }
      }
    ],
    "roundDetails": [
      {
        "round_number": 1,
        "duration_seconds": 120,
        "expression_info": {
          "concentration": 90(整数，百分制),
          "nervousness": 10(整数，百分制),
          "happiness": 20(整数，百分制),
          "doubtfulness": 5(整数，百分制),
          "adaptability": 85(整数，百分制),
          "emotionalStability": 80(整数，百分制),
          "confidence": 88(整数，百分制)
        },
        "integrated_score": {
          "major": 85(整数，百分制),
          "expression": 87(整数，百分制),
          "logic": 86(整数，百分制),
          "strain": 15(整数，百分制),
          "stable": 80(整数，百分制)
        }
      }
    ],
    "overallIntegratedScore": {
      "major": 85(整数，百分制),
      "expression": 87(整数，百分制),
      "logic": 86(整数，百分制),
      "strain": 15(整数，百分制),
      "stable": 80(整数，百分制)
    },
    "overallExpressionInfo": {
      "concentration": 90(整数，百分制),
      "nervousness": 10(整数，百分制),
      "happiness": 20(整数，百分制),
      "doubtfulness": 5(整数，百分制),
      "adaptability": 85(整数，百分制),
      "emotionalStability": 80(整数，百分制),
      "confidence": 88(整数，百分制)
    }
  },
  "totalInterviewTime": 600
}
"""
    # 创建实例
    spark_chat = SparkChat()
    print(infor)
    # 构造对话历史 - 使用json.dumps转换字典为字符串
    text_list = [
        {"role": "system",
         "content": prompt},
        {"role": "user", "content": json.dumps(infor, ensure_ascii=False, indent=2)}
    ]
    print(text_list)
    response = spark_chat.spark_main(text_list)
    return response
