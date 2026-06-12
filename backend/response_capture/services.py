from .models import Response


class ResponseService:
    @staticmethod
    def save_response(*, session, validated_data):
        question = validated_data.pop("question")
        return Response.objects.create(
            interview_session=session,
            question=question,
            **validated_data,
        )

    @staticmethod
    def upload_audio(instance, audio_file):
        instance.audio_file = audio_file
        instance.save(update_fields=["audio_file", "updated_at"])
        return instance

    @staticmethod
    def upload_video(instance, video_file):
        instance.video_file = video_file
        instance.save(update_fields=["video_file", "updated_at"])
        return instance

