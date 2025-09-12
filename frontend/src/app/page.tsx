import PlayingField from "@/components/game/PlayingField";
import HandHistory from "@/components/game/HandHistory";

export default function HomePage() {
  return (
    <main className="flex h-screen p-4 gap-4 bg-gray-50">
      {/* Left: Playing field */}
      <section className="flex-1">
        <PlayingField />
      </section>

      {/* Right: Hand history */}
      <section className="w-1/3">
        <HandHistory />
      </section>
    </main>
  );
}
