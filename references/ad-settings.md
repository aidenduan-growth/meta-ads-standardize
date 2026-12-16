# 广告与创意 · Ad

1. 对照原广告 ID 和当前 creative_id，读取 object_story_spec、asset_feed_spec、主页、Instagram 身份、原帖、合作授权、CTA、各版位链接和预览。区分单图、视频、轮播、混合及灵活素材。核实后填写 page_id、instagram_id、partnership、format、cta 和 landing_urls。
2. 分别检查 destination_spec.website.optimization、creative_sourcing_spec.destination_screenshot_spec、contextual_multi_ads。Related media 独立确认。只有实际读到关联数量才填写 related_media_count。
3. 检查 creative_features_spec。目标开启 text_translation、translate_voiceover、text_optimizations、multi_photo_to_video。语音仅适用于有旁白且支持的素材。核对真实预览，不能保证每个语言都获得配音。
4. 默认关闭 site_extensions、product_browsing、image_background_gen、image_animation、image_uncrop、image_brightness_and_contrast、video_auto_crop、video_filtering、video_uncrop、product_metadata_automation、hide_price、enhance_cta 和 inline_comment。
5. 保留 standard_enhancements 现状、cv_transformation、子项 customizations 和未知增强。不要回写弃用总开关。无能力确认的字段标 unknown，已确认不适用的字段列入 unsupported。
6. 需要替换创意时用原广告绑定候选，先对照身份、原帖、素材、文字、CTA、落地页和追踪值。若会改变未获授权的内容则跳过。提交后重新查询实际绑定对象。处理和审核状态单独列出。
