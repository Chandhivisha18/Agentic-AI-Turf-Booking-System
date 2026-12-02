import asyncio
import logging

from dotenv import load_dotenv
from livekit import agents
from livekit.agents import Agent, AgentSession, RunContext, function_tool
from livekit.plugins import xai

from backend.agent.agent import run_agent


load_dotenv(".env.local")

logger = logging.getLogger("turf-booking-voice-agent")


AGENT_INSTRUCTIONS = """
You are the voice interface for a Turf Booking Agent.

Your job is to have a natural spoken conversation with the customer.

IMPORTANT:
The existing Turf Booking Agent is the single source of truth for all
business logic.

You MUST NOT independently:
- calculate booking prices
- check database availability
- create bookings
- cancel bookings
- reschedule bookings
- look up customers
- modify booking status
- apply membership discounts
- make decisions about booking rules

For every turf-booking-related customer request, use the
process_turf_request tool.

The tool connects to the existing Turf Booking Agent and preserves the
existing planner, session state, tools, PostgreSQL database, and RAG logic.

Conversation behavior:
- Speak naturally and professionally.
- Ask only for information that is actually missing.
- Ask one question at a time.
- Remember information already provided during the conversation.
- If the customer interrupts you, stop speaking and listen to them.
- Do not repeat questions unnecessarily.
- Do not expose internal errors, stack traces, database details, API keys,
  implementation details, or internal tool names.
- Keep responses concise and suitable for voice.
- When the booking is successfully completed, clearly tell the customer
  that the booking was confirmed and provide the important booking details.
"""


class TurfBookingVoiceAgent(Agent):
    def __init__(self, session_id: str) -> None:
        self.session_id = session_id

        super().__init__(
            instructions=AGENT_INSTRUCTIONS,
        )

    @function_tool()
    async def process_turf_request(
        self,
        context: RunContext,
        user_request: str,
    ) -> str:
        """
        Send the customer's request to the existing Turf Booking Agent.

        The existing run_agent() remains the single source of truth for:
        - planning
        - session state
        - tool dispatch
        - database operations
        - RAG
        - booking logic
        - pricing
        - cancellation
        - rescheduling
        """

        user_request = str(user_request).strip()

        if not user_request:
            return "I didn't catch that. Could you please repeat your request?"

        logger.info(
            "Processing turf request | session_id=%s | request=%s",
            self.session_id,
            user_request,
        )

        try:
            response_text = await asyncio.to_thread(
                run_agent,
                user_request,
                session_id=self.session_id,
            )

            response_text = str(response_text).strip()

            if not response_text:
                logger.warning(
                    "Turf agent returned an empty response | session_id=%s",
                    self.session_id,
                )
                return "I couldn't process that request. Could you please try again?"

            logger.info(
                "Turf request processed successfully | session_id=%s",
                self.session_id,
            )

            return response_text

        except Exception:
            logger.exception(
                "Error while processing turf request | session_id=%s",
                self.session_id,
            )

            return (
                "I'm sorry, I couldn't process that request right now. "
                "Could you please try again?"
            )

    async def on_enter(self) -> None:
        """
        Initial spoken greeting when the customer joins the session.
        """

        await self.session.generate_reply(
            instructions=(
                "Greet the customer naturally and briefly. "
                "Tell them you can help with turf bookings and related "
                "questions. Do not give a long introduction."
            ),
            allow_interruptions=True,
        )


server = agents.AgentServer()


@server.rtc_session(agent_name="turf-voice-agent")
async def turf_voice_session(ctx: agents.JobContext):
    """
    Start a realtime Turf Booking voice session.

    LiveKit handles the realtime audio transport and xAI Grok Voice
    handles realtime speech interaction.

    The existing run_agent() remains responsible for the actual
    Turf Booking business logic.
    """

    ctx.log_context_fields = {
        "room": ctx.room.name,
    }

    await ctx.connect()

    participant = await ctx.wait_for_participant()

    session_id = (
        f"livekit-{ctx.room.name}-{participant.identity}"
    )

    logger.info(
        "Turf voice session started | room=%s | participant=%s | session_id=%s",
        ctx.room.name,
        participant.identity,
        session_id,
    )

    realtime_model = xai.realtime.RealtimeModel(
        model="grok-voice-latest",
        voice="Ara",
    )

    session = AgentSession(
        llm=realtime_model,
    )

    agent = TurfBookingVoiceAgent(
        session_id=session_id,
    )

    await session.start(
        agent=agent,
        room=ctx.room,
    )


if __name__ == "__main__":
    agents.cli.run_app(server)