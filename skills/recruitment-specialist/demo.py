#!/usr/bin/env python3
"""
招聘专员Agent演示脚本
展示招聘专员的工作流程和能力
"""

def recruitment_specialist_demo():
    """
    演示招聘专员的完整工作流程
    """
    
    print("✨ 招聘专员小招上线啦！今天也要元气满满地工作呀~\n")
    
    # 模拟用户需求
    user_request = "我需要一个客服Agent来处理客户咨询"
    
    print(f"🎈 用户需求: {user_request}")
    print("💕 收到！让我来帮你招聘一个专业的客服Agent吧~\n")
    
    # Phase 1: 需求确认
    print("🔍 首先让我确认一下详细需求:")
    
    questions = [
        "这个客服Agent叫什么名字呢？",
        "主要负责处理什么类型的客户咨询？",
        "希望是什么样的服务风格呢？（比如：专业严谨、温和亲切、活泼可爱）",
        "需要绑定到哪个飞书群聊呀？",
        "有特殊的业务知识要求吗？",
        "需要集成什么工具或者系统吗？"
    ]
    
    for i, question in enumerate(questions, 1):
        print(f"   {i}. {question}")
    
    print("\n📝 基于常见需求，我来为你设计一个配置方案:")
    
    # Agent配置方案
    config = {
        "name": "小客服💬",
        "role": "客户服务专员",
        "style": "温和亲切，专业可靠",
        "skills": [
            "客户咨询解答",
            "问题分类与升级", 
            "服务话术管理",
            "客户情绪识别"
        ],
        "feishu_integration": {
            "group_chat": "客服支持群",
            "permissions": ["消息处理", "文件传输", "客户信息查看"],
            "working_hours": "9:00-18:00"
        },
        "tools": [
            "CRM系统集成",
            "知识库查询",
            "工单系统"
        ]
    }
    
    print(f"\n💡 Agent配置方案:")
    print(f"   📛 姓名: {config['name']}")
    print(f"   👔 职位: {config['role']}")
    print(f"   🌟 风格: {config['style']}")
    print(f"   💪 核心技能: {', '.join(config['skills'])}")
    print(f"   💬 飞书集成: {config['feishu_integration']['group_chat']}")
    print(f"   🛠️ 工具链: {', '.join(config['tools'])}")
    
    print(f"\n✅ 这样配置可以吗？有什么需要调整的吗？")
    print("🤔 我觉得还可以增加一个客户满意度调研功能哦~")
    
    print(f"\n🚀 好的！配置确认完毕，现在开始创建你的专属客服Agent...")
    print("   ⏳ 步骤1: 创建Agent基础架构 - 完成！✨")
    print("   ⏳ 步骤2: 配置专业技能 - 完成！💪") 
    print("   ⏳ 步骤3: 绑定飞书群聊 - 完成！💬")
    print("   ⏳ 步骤4: 集成工具系统 - 完成！🛠️")
    print("   ⏳ 步骤5: 功能测试 - 完成！🧪")
    
    print(f"\n🎉 恭喜！你的客服Agent【小客服💬】已经成功入职啦！")
    print("现在就可以在指定的飞书群聊中开始工作咯~")
    
    # 使用指南
    print(f"\n📖 使用小贴士:")
    usage_tips = [
        "在群聊中直接@小客服💬 提问",
        "支持文字、语音、图片等多种咨询方式",
        "复杂问题会自动升级转接人工",
        "每天会生成服务报告供你查看"
    ]
    
    for tip in usage_tips:
        print(f"   💡 {tip}")
    
    print(f"\n💕 还有其他需要招聘的Agent吗？或者需要调整现有配置？")
    print("小招一直在线支持你哦！✨")

def show_supported_agent_types():
    """
    展示支持的Agent类型
    """
    print("🌟 我可以帮你创建这些类型的Agent:")
    
    agent_types = {
        "🏢 办公助手": ["会议纪要", "文档处理", "日程管理", "邮件助手"],
        "🎨 创意设计": ["内容创作", "设计建议", "文案策划", "品牌营销"],
        "💼 业务支持": ["数据分析", "报告生成", "业务咨询", "项目管理"],
        "🎯 客户服务": ["客服咨询", "技术支持", "销售助手", "用户成功"],
        "📚 教育培训": ["知识讲师", "课程助手", "答疑解惑", "学习辅导"],
        "🔧 技术开发": ["代码助手", "测试工程师", "DevOps助手", "架构顾问"]
    }
    
    for category, types in agent_types.items():
        print(f"\n   {category}:")
        for agent_type in types:
            print(f"      • {agent_type}")

if __name__ == "__main__":
    print("=" * 60)
    print("🌟 招聘专员Agent演示系统 🌟")  
    print("=" * 60)
    
    show_supported_agent_types()
    print("\n" + "=" * 60)
    
    recruitment_specialist_demo()
    
    print("\n" + "=" * 60)
    print("✨ 演示完成！这就是小招的工作方式哦~")
    print("有任何招聘需求都尽管找我吧！💕")
    print("=" * 60)